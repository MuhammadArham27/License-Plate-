<card gap={3}>
  <box background="#0d1117" theme="dark" radius="lg" padding={4} align="center" gap={3}>
    <svg viewBox="0 0 340 132" width="100%">
      <rect x="0" y="0" width="340" height="132" rx="12" fill="#0d1117"/>
      <path d="M116 13 H93 V35 M224 13 H247 V35 M93 69 V91 H116 M247 69 V91 H224" stroke="#42e3b4" strokeWidth="3" fill="none"/>
      <rect x="106" y="28" width="128" height="45" rx="6" stroke="#42e3b4" strokeWidth="1.5" fill="#192b30"/>
      <text x="170" y="56" textAnchor="middle" fill="#e5fff6" fontSize="15" fontFamily="monospace" fontWeight="bold">TS09AB1234</text>
      <path d="M99 51 H241" stroke="#42e3b4" strokeWidth=".7" opacity=".55"/>
      <text x="170" y="120" textAnchor="middle" fill="#42e3b4" fontSize="29" fontWeight="bold" letterSpacing="3">PLATEVISION</text>
    </svg>
    <title size="lg" textAlign="center">Automatic Number Plate Recognition System</title>
    <text textAlign="center" color="secondary" size="sm">Detect. Recognize. Analyze.</text>
    <row wrap="wrap" justify="center" gap={1}>
      {#each [["Python","3776ab"],["OpenCV","5c3ee8"],["FastAPI","009688"],["Tesseract OCR","43853d"],["JavaScript","c7a600"],["HTML5","e34f26"],["CSS3","1572b6"]] as tech}
        <box background={"#"+tech[1]} radius="sm" padding="4px 8px">
          <text color="#ffffff" weight="medium" size="xs">{tech[0]}</text>
        </box>
      {/each}
    </row>
    <divider color="#30363d"/>
    <text textAlign="center">An intelligent computer vision application designed to detect and recognize vehicle license plates through a modern web interface.</text>
    <grid columns={2} gap={2}>
      <grid-item>
        <box border={{size:1,color:"#30363d"}} radius="md" padding={3} align="center">
          <title color="#42e3b4" size="2xl">83.4%</title>
          <caption>Sample OCR confidence</caption>
        </box>
      </grid-item>
      <grid-item>
        <box border={{size:1,color:"#30363d"}} radius="md" padding={3} align="center">
          <title color="#42e3b4" size="2xl">1.264s</title>
          <caption>Sample processing time</caption>
        </box>
      </grid-item>
    </grid>
    <row justify="center">
      <text color="#42e3b4" size="sm">Overview · Features · Installation · Demo</text>
    </row>
  </box>
</card>

Complete README.md code
Open your existing README.md file, remove the old content and paste the entire code below.

GitHub will automatically render the badges, headings, images, tables and architecture diagram.

<CodeBlock language="markdown" editable>
<div align="center">

🚘 PlateVision
Intelligent Automatic Number Plate Recognition System
Detect. Recognize. Analyze.

An intelligent computer vision-based web application for automatic vehicle license plate detection and recognition using Python, OpenCV, and Tesseract OCR.

Overview •
Features •
Architecture •
Installation •
Results

<img src="screenshots/dashboard.png" alt="PlateVision Dashboard" width="100%">


</div>

📖 Overview
PlateVision is an Automatic Number Plate Recognition (ANPR) system that detects and extracts vehicle registration numbers from digital images using computer vision and Optical Character Recognition (OCR).

The application integrates OpenCV for image processing, Tesseract OCR for character recognition, and FastAPI for backend services. Its responsive web interface allows users to upload vehicle images, capture photographs through a webcam, and view recognition results.

The system has been successfully tested on synthetic and real vehicle number plates.
🎯 Project Objectives
- Automate the extraction of vehicle registration numbers.
- Reduce manual vehicle number identification.
- Apply computer vision and OCR techniques to real-world images.
- Provide a simple and interactive recognition dashboard.
- Demonstrate the integration of Python and modern web technologies.
✨ Key Features
Feature	Description
🚘 Automatic Plate Detection	Identifies license plate regions using OpenCV.
🔤 OCR Recognition	Extracts alphanumeric characters using Tesseract OCR.
📷 Webcam Capture	Supports capturing images through a camera.
📁 Image Upload	Upload vehicle photographs using a user-friendly interface.
🎯 Bounding Box	Highlights detected number plate regions.
✂️ Plate Extraction	Displays a cropped preview of the detected plate.
🇮🇳 Indian Plate Format	Performs format-aware validation of registration numbers.
📊 OCR Confidence	Displays estimated recognition confidence.
⚡ Processing Time	Measures the time required for recognition.
🕒 Session History	Maintains recognition results during the browser session.
📥 CSV Export	Exports recognition records in CSV format.
🎨 Modern Interface	Responsive dashboard with a dark-themed design.
🔒 Local Processing	Processes images locally after dependencies are installed.

🖥️ Application Screenshots
Dashboard
<div align="center">
  <img src="screenshots/dashboard.png" alt="PlateVision Dashboard" width="90%">
</div>

Successful Number Plate Recognition
<div align="center">
  <img src="screenshots/recognition.png" alt="Successful Recognition" width="90%">
</div>

Real Vehicle Testing
<div align="center">
  <img src="screenshots/real-vehicle.png" alt="Real Vehicle Number Plate Recognition" width="90%">
</div>

🏗️ System Architecture
#chatgpt-mermaid-_r_h2s_{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:14px;fill:rgb(255, 255, 255);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-_r_h2s_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_h2s_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_h2s_ .error-icon{fill:rgba(255, 255, 255, 0.03137254901960784);}#chatgpt-mermaid-_r_h2s_ .error-text{fill:rgb(255, 255, 255);stroke:rgb(255, 255, 255);}#chatgpt-mermaid-_r_h2s_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-_r_h2s_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-_r_h2s_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-_r_h2s_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-_r_h2s_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-_r_h2s_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-_r_h2s_ .marker{fill:rgba(255, 255, 255, 0.4980392156862745);stroke:rgba(255, 255, 255, 0.4980392156862745);}#chatgpt-mermaid-_r_h2s_ .marker.cross{stroke:rgba(255, 255, 255, 0.4980392156862745);}#chatgpt-mermaid-_r_h2s_ svg{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:14px;}#chatgpt-mermaid-_r_h2s_ p{margin:0;}#chatgpt-mermaid-_r_h2s_ .label{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:rgb(255, 255, 255);}#chatgpt-mermaid-_r_h2s_ .cluster-label text{fill:rgb(255, 255, 255);}#chatgpt-mermaid-_r_h2s_ .cluster-label span{color:rgb(255, 255, 255);}#chatgpt-mermaid-_r_h2s_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-_r_h2s_ .label text,#chatgpt-mermaid-_r_h2s_ span{fill:rgb(255, 255, 255);color:rgb(255, 255, 255);}#chatgpt-mermaid-_r_h2s_ .node rect,#chatgpt-mermaid-_r_h2s_ .node circle,#chatgpt-mermaid-_r_h2s_ .node ellipse,#chatgpt-mermaid-_r_h2s_ .node polygon,#chatgpt-mermaid-_r_h2s_ .node path{fill:rgb(26, 40, 61);stroke:rgb(31, 78, 148);stroke-width:1px;}#chatgpt-mermaid-_r_h2s_ .rough-node .label text,#chatgpt-mermaid-_r_h2s_ .node .label text,#chatgpt-mermaid-_r_h2s_ .image-shape .label,#chatgpt-mermaid-_r_h2s_ .icon-shape .label{text-anchor:middle;}#chatgpt-mermaid-_r_h2s_ .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#chatgpt-mermaid-_r_h2s_ .rough-node .label,#chatgpt-mermaid-_r_h2s_ .node .label,#chatgpt-mermaid-_r_h2s_ .image-shape .label,#chatgpt-mermaid-_r_h2s_ .icon-shape .label{text-align:center;}#chatgpt-mermaid-_r_h2s_ .node.clickable{cursor:pointer;}#chatgpt-mermaid-_r_h2s_ .root .anchor path{fill:rgba(255, 255, 255, 0.4980392156862745)!important;stroke-width:0;stroke:rgba(255, 255, 255, 0.4980392156862745);}#chatgpt-mermaid-_r_h2s_ .arrowheadPath{fill:rgba(255, 255, 255, 0.4980392156862745);}#chatgpt-mermaid-_r_h2s_ .edgePath .path{stroke:rgba(255, 255, 255, 0.4980392156862745);stroke-width:1px;}#chatgpt-mermaid-_r_h2s_ .flowchart-link{stroke:rgba(255, 255, 255, 0.4980392156862745);fill:none;}#chatgpt-mermaid-_r_h2s_ .edgeLabel{background-color:rgba(24, 24, 24, 1);text-align:center;}#chatgpt-mermaid-_r_h2s_ .edgeLabel p{background-color:rgba(24, 24, 24, 1);}#chatgpt-mermaid-_r_h2s_ .edgeLabel rect{opacity:0.5;background-color:rgba(24, 24, 24, 1);fill:rgba(24, 24, 24, 1);}#chatgpt-mermaid-_r_h2s_ .labelBkg{background-color:rgba(24, 24, 24, 0.5);}#chatgpt-mermaid-_r_h2s_ .cluster rect{fill:rgba(255, 255, 255, 0.03137254901960784);stroke:rgba(255, 255, 255, 0.082);stroke-width:1px;}#chatgpt-mermaid-_r_h2s_ .cluster text{fill:rgb(255, 255, 255);}#chatgpt-mermaid-_r_h2s_ .cluster span{color:rgb(255, 255, 255);}#chatgpt-mermaid-_r_h2s_ div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:12px;background:rgba(255, 255, 255, 0.03137254901960784);border:1px solid rgba(255, 255, 255, 0.082);border-radius:2px;pointer-events:none;z-index:100;}#chatgpt-mermaid-_r_h2s_ .flowchartTitleText{text-anchor:middle;font-size:18px;fill:rgb(255, 255, 255);}#chatgpt-mermaid-_r_h2s_ rect.text{fill:none;stroke-width:0;}#chatgpt-mermaid-_r_h2s_ .icon-shape,#chatgpt-mermaid-_r_h2s_ .image-shape{background-color:rgba(24, 24, 24, 1);text-align:center;}#chatgpt-mermaid-_r_h2s_ .icon-shape p,#chatgpt-mermaid-_r_h2s_ .image-shape p{background-color:rgba(24, 24, 24, 1);padding:2px;}#chatgpt-mermaid-_r_h2s_ .icon-shape .label rect,#chatgpt-mermaid-_r_h2s_ .image-shape .label rect{opacity:0.5;background-color:rgba(24, 24, 24, 1);fill:rgba(24, 24, 24, 1);}#chatgpt-mermaid-_r_h2s_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-_r_h2s_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-_r_h2s_ .node .neo-node{stroke:rgb(31, 78, 148);}#chatgpt-mermaid-_r_h2s_ [data-look="neo"].node rect,#chatgpt-mermaid-_r_h2s_ [data-look="neo"].cluster rect,#chatgpt-mermaid-_r_h2s_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-_r_h2s_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_h2s_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-_r_h2s_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-_r_h2s_-gradient);stroke-width:1px;}#chatgpt-mermaid-_r_h2s_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_h2s_ [data-look="neo"].node .neo-line path{stroke:rgb(31, 78, 148);filter:none;}#chatgpt-mermaid-_r_h2s_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-_r_h2s_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_h2s_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-_r_h2s_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-_r_h2s_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_h2s_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-_r_h2s_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_h2s_ .node text{font-size:14px;font-weight:600;letter-spacing:normal;fill:rgb(153, 206, 255);}#chatgpt-mermaid-_r_h2s_ .edgeLabels text{font-size:13px;font-weight:600;letter-spacing:-0.08px;fill:rgb(153, 206, 255);}#chatgpt-mermaid-_r_h2s_ .node tspan[font-weight="normal"],#chatgpt-mermaid-_r_h2s_ .edgeLabels tspan[font-weight="normal"]{font-weight:600;}#chatgpt-mermaid-_r_h2s_ .edgeLabel .label rect{opacity:1;rx:13px;ry:13px;fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-width:1px;}#chatgpt-mermaid-_r_h2s_ .node rect,#chatgpt-mermaid-_r_h2s_ .node circle,#chatgpt-mermaid-_r_h2s_ .node ellipse,#chatgpt-mermaid-_r_h2s_ .node polygon,#chatgpt-mermaid-_r_h2s_ .node path{fill:rgb(0, 40, 77);stroke:rgba(255, 255, 255, 0.1);stroke-width:1px;}#chatgpt-mermaid-_r_h2s_ .node rect{rx:16px;ry:16px;}#chatgpt-mermaid-_r_h2s_ .mermaid-decision .label-container{fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-dasharray:2,2;}#chatgpt-mermaid-_r_h2s_ .edgePaths .flowchart-link{stroke:rgba(255, 255, 255, 0.498);stroke-width:1px;stroke-linecap:round;stroke-linejoin:round;}#chatgpt-mermaid-_r_h2s_ .marker{fill:rgba(255, 255, 255, 0.498);stroke:rgba(255, 255, 255, 0.498);}#chatgpt-mermaid-_r_h2s_ :root{--mermaid-font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;}Image Upload or CameraCaptureFastAPI BackendOpenCV Image ProcessingGrayscale ConversionNoise Reduction and EdgeDetectionLicense Plate LocalizationNumber Plate ExtractionTesseract OCR EngineText Cleaning and FormatValidationRecognition ResultWeb DashboardSession History and CSV Export





⚙️ How It Works
1. Image Acquisition: The user uploads a vehicle image or captures a photograph using the webcam.
2. Image Preprocessing: OpenCV converts the image into grayscale and applies image enhancement techniques.
3. Plate Localization: Potential number plate regions are identified using computer vision techniques.
4. Plate Extraction: The detected region is cropped for character recognition.
5. Character Recognition: Tesseract OCR extracts the letters and digits from the plate.
6. Format Validation: The recognized text is cleaned and checked against supported registration formats.
7. Result Visualization: The dashboard displays the recognized number, bounding box, confidence, processing time, and plate preview.
🛠️ Technology Stack
Category	Technologies
Programming Language	Python
Backend Framework	FastAPI
Computer Vision	OpenCV
Optical Character Recognition	Tesseract OCR
Numerical Computing	NumPy
Frontend	HTML5, CSS3, JavaScript
Server	Uvicorn
Development Environment	Visual Studio Code
Version Control	Git and GitHub

📂 Project Structure
PlateVision/
│
├── app.py                  # FastAPI backend
├── recognition.py          # Plate detection and OCR
├── requirements.txt        # Python dependencies
├── start_windows.bat       # Windows startup script
├── README.md               # Project documentation
├── .gitignore              # Git exclusion rules
│
├── static/
│   ├── index.html          # Website interface
│   ├── style.css           # Dashboard styling
│   ├── app.js              # Frontend functionality
│   └── demo.jpg            # Synthetic demo image
│
├── screenshots/
│   ├── dashboard.png
│   ├── recognition.png
│   └── real-vehicle.png
│
└── tests/
    └── test_app.py          # Automated tests


🚀 Installation and Setup
Prerequisites
Ensure that the following software is installed:
- Python 3.11 or 3.12
- Git
- Tesseract OCR
- A modern web browser