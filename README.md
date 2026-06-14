# FastAPI PDF Download Example

Serves an HTML page with a "Download PDF" button that converts the page to PDF in the browser using `html2pdf.js`.

Quick start:

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Run the app:

```bash
uvicorn main:app --reload --port 8000
```

3. Open http://127.0.0.1:8000 in your browser and click "Download PDF".
