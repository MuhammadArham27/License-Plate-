# PlateVision — Automatic Number Plate Recognition

A Python mini-project with a responsive browser interface. OpenCV proposes plate regions from a single image; Tesseract OCR extracts alphanumeric characters. No paid API, internet service, or training dataset is needed at runtime. The server listens on localhost by default.

## Windows setup

1. Install Python 3.11 or 3.12 (with the Python launcher and PATH option).
2. Install the **Tesseract OCR engine** with English language data. See the official project's installation instructions: https://tesseract-ocr.github.io/tessdoc/Installation.html . The Python package pytesseract is a wrapper, not the OCR engine itself. The program checks PATH and `C:\Program Files\Tesseract-OCR\tesseract.exe` automatically.
3. Extract this ZIP. Open the PlateVision folder and double-click `start_windows.bat`. It creates a virtual environment and installs Python dependencies (internet needed for installation).
4. Open http://127.0.0.1:8000 in a browser. Select **Try a synthetic demo image** and **Scan number plate**. The expected synthetic text is TS09AB1234.

Manual PowerShell alternative, in the extracted folder:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

If Tesseract is installed elsewhere, before starting the server set:

```powershell
$env:TESSERACT_CMD = 'C:\your\path\tesseract.exe'
```

Linux/macOS: install Tesseract with the operating system's package manager (e.g. `sudo apt install tesseract-ocr` or `brew install tesseract`), then `python3 -m venv .venv`, `source .venv/bin/activate`, `pip install -r requirements.txt`, `python app.py`.

## Usage

- Upload a JPG, PNG, or WebP image (8 MB maximum, 16 megapixels maximum), or capture one photo with the browser camera permission.
- Click Scan number plate. The result includes the recognized number, annotated image, cropped region, estimated OCR confidence, processing time, and format check.
- Session history is held in browser memory only; CSV export and clearing are optional. The server does not intentionally persist images or results. The multipart framework may use temporary files during uploads, which are closed after processing.
- Use only images you have permission to process. No automatic camera recording, vehicle owner lookup, or public surveillance functionality is included.

## Architecture

Browser (HTML/CSS/JavaScript) → FastAPI POST `/api/recognize` → image validation → OpenCV grayscale, filtering, edge detection, morphology and contour-based candidate selection → Tesseract OCR → ranked candidates → JSON and annotated preview → browser result.

## Files

- `app.py`: server, API endpoints and image encoding
- `recognition.py`: image validation, plate detection and OCR
- `static/`: website frontend and synthetic demo image
- `requirements.txt`: Python dependencies
- `start_windows.bat`: Windows launcher
- `tests/test_app.py`: API integration tests

## Test and limitations

Install test dependency `pip install httpx`, then run `python -m unittest discover -s tests -v` from the project folder. OCR tests require the Tesseract engine. Tests cover homepage, invalid image, blank image and synthetic plate recognition. A real camera and varied real vehicle images have not been tested. This is a classical computer vision academic prototype, not a trained detector or production ANPR system. It finds at most one plate per image; angled, blurry, small, two-line, unusual fonts and low-light plates may fail. The Indian-format check is a simple pattern heuristic, not registration verification. If the common 10-character pattern has one ambiguous character, a suggested correction may be shown with raw OCR text. OCR confidence refers to raw OCR output and is not a probability of complete plate correctness. Always verify the text manually.

FastAPI was selected instead of Flask because it was available for actual integration testing in the build environment. Windows launcher and browser hardware behavior still need local validation. Keep the service on localhost; the demo has no authentication or production rate limiting.
