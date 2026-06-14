import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
import io
from xhtml2pdf import pisa

app = FastAPI()
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request,"index.html")


@app.post("/generate-report")
async def generate_report(payload: dict):
    """Generate a PDF from incoming JSON payload using an HTML template.

    Payload example: {"name": "Alice", "score": 42}
    """
    # Render HTML template with payload data
    template = templates.get_template("report.html")
    html_content = template.render(data=payload)

    # Convert HTML to PDF using xhtml2pdf
    pdf_buffer = io.BytesIO()
    pisa.CreatePDF(io.StringIO(html_content), pdf_buffer)
    pdf_buffer.seek(0)

    # Return PDF as download
    return StreamingResponse(pdf_buffer, media_type="application/pdf", headers={"Content-Disposition": "attachment; filename=report.pdf"})


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
