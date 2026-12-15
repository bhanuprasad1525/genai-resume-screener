import PyPDF2

def parse_resumes(uploaded_files):
    resumes = []
    for file in uploaded_files:
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        resumes.append({
            "filename": file.name,
            "text": text
        })
    return resumes
