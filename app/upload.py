from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel

import os

from app.rag import extract_text_from_pdf
from app.rag import create_vector_store
from app.rag import ask_question

router = APIRouter()

UPLOAD_FOLDER = "data"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    extracted_text = extract_text_from_pdf(file_path)

    chunks_created = create_vector_store(extracted_text)

    return {
        "message": "PDF processado com sucesso",
        "filename": file.filename,
        "chunks_created": chunks_created
    }


class QuestionRequest(BaseModel):
    question: str


@router.post("/ask")
async def ask_pdf(question_request: QuestionRequest):

    response = ask_question(question_request.question)

    return {
        "question": question_request.question,
        "answer": response
    }