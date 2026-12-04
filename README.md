<div align="center">

# PlateVision

### Automatic Number Plate Recognition

**From vehicle image to readable registration number.**

![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Tesseract](https://img.shields.io/badge/Tesseract-OCR-2088A0?style=for-the-badge)

![Status](https://img.shields.io/badge/Status-Fully%20functional-2EA043?style=flat-square)
![Testing](https://img.shields.io/badge/Testing-All%20listed%20checks%20passed-2EA043?style=flat-square)
![Processing](https://img.shields.io/badge/Processing-Local-0D9488?style=flat-square)
![Project](https://img.shields.io/badge/Project-Computer%20Science-64748B?style=flat-square)

[Demo](#demo) · [Features](#features) · [Architecture](#architecture) · [Quick start](#quick-start) · [Testing](#testing)

</div>

---

PlateVision is a computer vision web application that detects vehicle license plates in images and extracts their registration numbers using OpenCV and Tesseract OCR. A FastAPI backend connects the recognition pipeline to a responsive dashboard with annotated previews, confidence estimates and CSV export.

## Demo

![PlateVision dashboard showing successful synthetic plate recognition](screenshots/platevision-demo.png)

<div align="center">

| Recognized plate | OCR confidence | Processing time |
| :---: | :---: | :---: |
| **`TS09AB1234`** | **83.4%** | **1.264 s** |

<sub>Observed result from a single synthetic plate test on Windows; not a benchmark or overall accuracy measurement.</sub>

</div>

## Features

| Capability | What it does |
| --- | --- |
| Image input | Upload an image or capture a photo with permission using a webcam. |
| Plate localization | Finds a candidate plate region and draws a bounding box. |
| Character recognition | Extracts letters and digits using Tesseract OCR. |
| Format checking | Checks common Indian registration patterns and suggests corrections for ambiguous characters. |
| Result dashboard | Shows recognized text, cropped plate, OCR confidence and elapsed time. |
| Session history | Retains scan results in the current browser tab, with CSV export. |
| Local processing | Runs without a paid API or cloud inference service after setup. |

## Architecture

```mermaid
flowchart LR
    A[Image input] --> B[FastAPI]
    B --> C[OpenCV preprocessing]
    C --> D[Plate localization]
    D --> E[Tesseract OCR]
    E --> F[Text and format checks]
    F --> G[Dashboard]
```

The backend validates the input image, applies grayscale conversion, filtering and edge-based processing, then evaluates candidate regions with OCR. The result returns to the browser along with a visual preview and recognition metadata.

## Quick start

**Requirements:** Python 3.11 or 3.12, Git, and the Tesseract OCR engine with English language data.

### 1. Clone the repository

```powershell
git clone https://github.com/MuhammadArham27/License-Plate-.git PlateVision
cd PlateVision
```

### 2. Install Tesseract on Windows

```powershell
winget install -e --id UB-Mannheim.TesseractOCR
```

If installed in the default directory, add it to the current terminal's PATH:

```powershell
$env:Path += ";C:\Program Files\Tesseract-OCR"
tesseract --version
tesseract --list-langs
```

Ensure `eng` is listed. See the [Tesseract installation guide](https://tesseract-ocr.github.io/tessdoc/Installation.html) for other platforms or installation paths.

### 3. Install dependencies and run

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Open **[http://127.0.0.1:8000](http://127.0.0.1:8000)** in your browser.

Select **Try a synthetic demo image**, then **Scan number plate**. The expected demo result is `TS09AB1234`. Alternatively, run `start_windows.bat` on Windows after installing the prerequisites.

## Project structure

```text
PlateVision/
├── app.py                 # FastAPI server and endpoints
├── recognition.py         # Detection and OCR pipeline
├── requirements.txt       # Python dependencies
├── start_windows.bat      # Windows launcher
├── static/                # HTML, CSS, JavaScript and demo image
├── tests/                 # API integration tests
├── screenshots/           # Demo screenshot
└── README.md
```

## API

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Web interface |
| `GET` | `/api/health` | Service and OCR status |
| `POST` | `/api/recognize` | Recognize a plate from a multipart image upload |

## Testing

All five functional test scenarios have been verified on Windows.

| Scenario | Status |
| --- | --- |
| Synthetic plate recognition | ✅ Passed |
| Real vehicle image recognition | ✅ Passed |
| Bounding box and cropped preview | ✅ Passed |
| Webcam hardware test | ✅ Passed |
| Manual CSV export test | ✅ Passed |

Run the included API integration tests with Tesseract installed:

```powershell
.\.venv\Scripts\python.exe -m pip install httpx
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Limitations & roadmap

This academic project uses classical computer vision, not a trained deep learning detector. It returns at most one plate per image. Recognition can degrade with blur, low lighting, unusual fonts or extreme angles. Format checks do not verify vehicle registrations, and OCR confidence is not a guarantee of correctness.

Possible improvements include learned plate detection, better low-light preprocessing, multi-plate recognition and an authorized parking-management workflow.

Use images you have permission to process. The application does not perform vehicle owner lookup and is intended to run locally; it is not a production-hardened public service.

---

<div align="center">

**Developed by [Muhammad Arham](https://github.com/MuhammadArham27)**

Computer Science mini project · Python & Computer Vision

</div>
