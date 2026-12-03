from pypdf import PdfReader
from docx import Document
from pathlib import Path

def extract_text(file):
    resume=""
    name = getattr(file, "name", str(file))
    ext = Path(name).suffix.lower()
    if ext == '.pdf':
        reader = PdfReader(file)
        resume = ""
        for page in reader.pages:
            resume+= (page.extract_text() or "") + "\n"

        if not resume.strip():
            raise ValueError("Could not extract text from this PDF")
        return resume

    elif ext == '.docx':
        reader = Document(file)

        resume = ""
        for para in reader.paragraphs:
            resume+= para.text + "\n"

        if not resume.strip():
            raise ValueError("Could not extract text from this DOCX")
        return  resume

    else:
        raise ValueError("Wrong file type uploaded !!")