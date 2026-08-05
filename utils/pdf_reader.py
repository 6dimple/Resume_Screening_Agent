import os
from PyPDF2 import PdfReader


def extract_text_from_pdf(pdf_path):
    """
    Extract text from a single PDF file.
    """
    text = ""

    try:
        reader = PdfReader(pdf_path)

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")

    return text


def read_all_resumes(folder_path):
    """
    Read every PDF inside a folder.
    Returns a dictionary:
    {
        "resume1.pdf": "...text...",
        "resume2.pdf": "...text...",
        "resume3.pdf": "...text..."
    }
    """

    resumes = {}

    if not os.path.exists(folder_path):
        print("Resume folder not found.")
        return resumes

    for file in os.listdir(folder_path):

        if file.lower().endswith(".pdf"):

            pdf_path = os.path.join(folder_path, file)

            resume_text = extract_text_from_pdf(pdf_path)

            resumes[file] = resume_text

    return resumes