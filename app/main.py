from fastapi import FastAPI, File, UploadFile
from fastapi.responses import PlainTextResponse
from app.agent import process_request

app = FastAPI()

@app.post("/api/", response_class=PlainTextResponse)
async def analyze(questions: UploadFile = File(...), files: list[UploadFile] = File(default=[])):
    result = await process_request(questions, files)
    return result
