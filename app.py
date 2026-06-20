from client.groq.groqtemplate import generate_groq_response
from fastapi import  FastAPI, UploadFile, File
from filereader import read_file
from prompt import generate_prompt
import json
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()



app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def hello():
    return {"message": "Hello World"}

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    return {
        "filename": file.filename,
        "content_type": file.content_type
    }
@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    job_description: UploadFile = File(...)
):
    resume_text =  read_file(file)
    job_description_text = read_file(job_description)

    # Here you can call your prompt generation and Groq response functions
    prompt = generate_prompt(resume_text, job_description_text)
    groq_response = generate_groq_response(prompt)

    return {
        "groq_response": json.loads(groq_response) 
    } 