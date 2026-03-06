"""
Main FastAPI Application - Multi-Agent AI Framework Backend
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel
from typing import Optional
import os

from agents.orchestrator import OrchestratorAgent

app = FastAPI(title="Multi-Agent AI Framework", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Orchestrator
orchestrator = OrchestratorAgent(db_path="retail_banking.db")

# Request Models
class QuestionRequest(BaseModel):
    question: str
    user_id: Optional[str] = None


# Response Model
class QuestionResponse(BaseModel):
    status: str
    message: str
    pdf_path: Optional[str] = None
    summary: Optional[str] = None
    query_results_count: Optional[int] = None
    error: Optional[str] = None


# Root Endpoint
@app.get("/", response_class=HTMLResponse)
async def root():
    frontend_path = os.path.join("frontend", "index.html")

    if os.path.exists(frontend_path):
        with open(frontend_path, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())

    return HTMLResponse(content="""
    <html>
        <head><title>Multi-Agent AI Framework</title></head>
        <body style="font-family: Arial; padding: 40px; text-align: center;">
            <h1>Multi-Agent AI Framework API</h1>
            <p>Frontend not found. Please use API endpoints:</p>
        </body>
    </html>
    """)


# API Info
@app.get("/api")
async def api_info():
    return {
        "message": "Multi-Agent AI Framework API",
        "version": "1.0.0",
        "endpoints": {
            "/ask": "POST - Ask question",
            "/download/{filename}": "Download PDF",
            "/health": "Health check",
            "/agents": "Agent status"
        }
    }


# Health Check
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "database": "connected" if os.path.exists("retail_banking.db") else "not found"
    }


# Agent Info
@app.get("/agents")
async def get_agents():
    return orchestrator.get_agent_status()


# Ask Question
@app.post("/ask", response_model=QuestionResponse)
async def ask_question(request: QuestionRequest):

    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    try:

        result = await orchestrator.execute(request.question)

        pdf_path = result.get("pdf_path")
        summary = result.get("summary")
        query_results = result.get("query_results", [])

        pdf_filename = os.path.basename(pdf_path) if pdf_path else None

        return QuestionResponse(
            status="success",
            message="Question processed successfully",
            pdf_path=pdf_filename,
            summary=summary,
            query_results_count=len(query_results)
        )

    except Exception as e:

        print("SERVER ERROR:", str(e))

        return QuestionResponse(
            status="error",
            message="Failed to process question",
            error=str(e)
        )


# Download PDF
@app.get("/download/{filename}")
async def download_pdf(filename: str):

    file_path = os.path.join("pdf_outputs", filename)

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="PDF file not found")

    return FileResponse(
        file_path,
        media_type="application/pdf",
        filename=filename
    )


# List PDFs
@app.get("/pdfs")
async def list_pdfs():

    pdf_dir = "pdf_outputs"

    if not os.path.exists(pdf_dir):
        return {"pdfs": []}

    pdfs = [f for f in os.listdir(pdf_dir) if f.endswith(".pdf")]

    return {"pdfs": sorted(pdfs, reverse=True)}


# Run Server
if __name__ == "__main__":

    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)