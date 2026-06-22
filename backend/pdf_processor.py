from PyPDF2 import PdfReader

MAX_CHARS = 12000

def extract_pdf_text(uploaded_file):

    pdf = PdfReader(uploaded_file)

    text = ""

    for page in pdf.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text[:MAX_CHARS]