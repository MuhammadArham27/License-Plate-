"""Local, single-image number plate recognition; no external API calls."""
import os
import re
import shutil
from pathlib import Path
import cv2
import numpy as np
import pytesseract
from PIL import Image
from io import BytesIO

MAX_PIXELS = 16_000_000
MAX_BYTES = 8 * 1024 * 1024
INDIAN = re.compile(r'^(?:[A-Z]{2}[0-9]{1,2}[A-Z]{0,3}[0-9]{4}|[0-9]{2}BH[0-9]{4}[A-Z]{1,2})$')


def configure_ocr():
    path = os.getenv('TESSERACT_CMD') or shutil.which('tesseract')
    if not path and os.name == 'nt':
        candidate = Path(r'C:\Program Files\Tesseract-OCR\tesseract.exe')
        if candidate.is_file():
            path = str(candidate)
    if not path:
        raise RuntimeError('Tesseract OCR is not installed or not on PATH. See README.md.')
    pytesseract.pytesseract.tesseract_cmd = path


def decode_image(data):
    if not data or len(data) > MAX_BYTES:
        raise ValueError('Choose an image smaller than 8 MB.')
    try:
        with Image.open(BytesIO(data)) as im:
            if im.format not in ('JPEG', 'PNG', 'WEBP'):
                raise ValueError('Only JPG, PNG and WebP images are supported.')
            if im.width * im.height > MAX_PIXELS:
                raise ValueError('Image exceeds the 16 megapixel limit.')
            from PIL import ImageOps
            rgb = np.asarray(ImageOps.exif_transpose(im).convert('RGB'))
        return cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    except (OSError, Image.DecompressionBombError) as exc:
        raise ValueError('The uploaded file is not a valid supported image.') from exc


def candidates(image):
    h, w = image.shape[:2]
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.bilateralFilter(gray, 9, 75, 75)
    edges = cv2.Canny(blur, 60, 180)
    closed = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, np.ones((3, 7), np.uint8))
    contours, _ = cv2.findContours(closed, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    boxes = []
    for contour in sorted(contours, key=cv2.contourArea, reverse=True)[:100]:
        x, y, bw, bh = cv2.boundingRect(contour)
        ratio = bw / max(bh, 1)
        area = bw * bh / (w * h)
        fill = cv2.contourArea(contour) / max(bw * bh, 1)
        if 1.8 <= ratio <= 7.5 and bw >= 70 and bh >= 19 and .006 <= area <= .85 and fill > .35:
            score = min(fill, 1) + min(area * 8, .6) - abs(ratio - 4) * .06
            boxes.append((score, (x, y, bw, bh)))
    boxes.sort(reverse=True)
    selected = []
    for _, box in boxes:
        x, y, bw, bh = box
        if any(abs(x-a)<max(10,bw*.1) and abs(y-b)<max(10,bh*.15) and abs(bw-c)<bw*.2 for a,b,c,d in selected):
            continue
        selected.append(box)
        if len(selected) == 5:
            break
    if 1.8 <= w / h <= 7.5:
        selected.append((0, 0, w, h))
    return selected


def normalize_plate(raw):
    # Only suggest a correction for the common 2-letter, 2-digit,
    # 2-letter, 4-digit pattern; retain raw OCR for review.
    if INDIAN.fullmatch(raw) or len(raw) != 10:
        return raw
    digits = str.maketrans({'O':'0','I':'1','S':'5','B':'8','Z':'2'})
    letters = str.maketrans({'0':'O','1':'I','5':'S','8':'B','2':'Z'})
    candidate = raw[:2].translate(letters) + raw[2:4].translate(digits) + raw[4:6].translate(letters) + raw[6:].translate(digits)
    if INDIAN.fullmatch(candidate) and sum(a != b for a,b in zip(raw,candidate)) == 1:
        return candidate
    return raw


def read_plate(crop):
    gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
    scale = max(1, min(4, 120 / gray.shape[0]))
    gray = cv2.resize(gray, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    results = []
    for variant in (gray, binary):
        if np.mean(variant) < 110:
            variant = 255 - variant
        variant = cv2.copyMakeBorder(variant, 12, 12, 12, 12, cv2.BORDER_CONSTANT, value=255)
        data = pytesseract.image_to_data(variant, config='-l eng --oem 3 --psm 7', output_type=pytesseract.Output.DICT, timeout=4)
        tokens, scores = [], []
        for word, conf in zip(data['text'], data['conf']):
            word = re.sub(r'[^A-Z0-9]', '', word.upper())
            confidence = float(conf)
            if word and confidence >= 0:
                tokens.append(word)
                scores.extend([confidence] * len(word))
        plate = ''.join(tokens)
        confidence = sum(scores) / len(scores) if scores else 0
        if 5 <= len(plate) <= 12 and any(c.isdigit() for c in plate) and confidence >= 15:
            normalized = normalize_plate(plate)
            results.append((confidence + (25 if INDIAN.fullmatch(normalized) else 0) - (5 if normalized != plate else 0), normalized, confidence, plate))
    return max(results, default=None)


def recognize(image):
    configure_ocr()
    h, w = image.shape[:2]
    ratio = min(1, 1400 / max(h, w))
    if ratio < 1:
        image = cv2.resize(image, (int(w * ratio), int(h * ratio)), interpolation=cv2.INTER_AREA)
    best = None
    for box in candidates(image):
        x, y, bw, bh = box
        # Remove a thin border where possible; OCR reads only the candidate region.
        inset = max(1, int(bh * .04))
        crop = image[y+inset:y+bh-inset, x+inset:x+bw-inset]
        if crop.size == 0:
            continue
        try:
            result = read_plate(crop)
        except RuntimeError:
            continue
        if result and (best is None or result[0] > best[0]):
            best = (*result, box)
        if result and INDIAN.fullmatch(result[1]) and result[2] >= 85:
            break
    if best is None:
        return {'plate': None, 'confidence': None, 'format': None, 'box': None, 'raw_plate': None}, image, None
    _, plate, confidence, raw_plate, (x,y,bw,bh) = best
    preview = image.copy()
    cv2.rectangle(preview, (x,y), (x+bw,y+bh), (111,230,45), 3)
    cv2.putText(preview, plate, (x,max(24,y-9)), cv2.FONT_HERSHEY_SIMPLEX, .8, (111,230,45), 2, cv2.LINE_AA)
    return {'plate': plate, 'raw_plate': raw_plate, 'confidence': round(confidence,1), 'format': 'Indian format' if INDIAN.fullmatch(plate) else 'Unverified format', 'box': [x,y,bw,bh]}, preview, image[y:y+bh,x:x+bw]
