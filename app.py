from pathlib import Path
import base64
import time
import cv2
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.concurrency import run_in_threadpool
from recognition import decode_image, recognize, MAX_BYTES, configure_ocr

ROOT = Path(__file__).resolve().parent
app = FastAPI(title='PlateVision', version='1.0')
app.mount('/static', StaticFiles(directory=ROOT / 'static'), name='static')

@app.get('/')
def home():
    return FileResponse(ROOT / 'static' / 'index.html')

@app.get('/api/health')
def health():
    try:
        configure_ocr()
        return {'ready': True}
    except RuntimeError as exc:
        return {'ready': False, 'message': str(exc)}

def image_url(image):
    if image is None:
        return None
    ok, encoded = cv2.imencode('.jpg', image, [cv2.IMWRITE_JPEG_QUALITY, 85])
    if not ok:
        raise RuntimeError('Preview encoding failed.')
    return 'data:image/jpeg;base64,' + base64.b64encode(encoded).decode('ascii')

def process(data):
    start = time.perf_counter()
    result, preview, crop = recognize(decode_image(data))
    return {**result, 'preview': image_url(preview), 'crop': image_url(crop), 'elapsed_ms': round((time.perf_counter()-start)*1000)}

@app.post('/api/recognize')
async def scan(image: UploadFile = File(...)):
    try:
        data = await image.read(MAX_BYTES + 1)
        return await run_in_threadpool(process, data)
    except ValueError as exc:
        return JSONResponse({'error': str(exc)}, status_code=400)
    except RuntimeError as exc:
        return JSONResponse({'error': str(exc)}, status_code=503)
    except Exception:
        return JSONResponse({'error': 'Recognition failed. Try a clearer image and check the OCR installation.'}, status_code=500)
    finally:
        await image.close()

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=8000)
