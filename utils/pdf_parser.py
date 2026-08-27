import pypdf
from typing import Optional

def extract_text_from_pdf(file_stream) -> Optional[str]:
    """Extrae el texto plano de un archivo PDF subido a Streamlit."""
    try:
        reader = pypdf.PdfReader(file_stream)
        text = ""
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
        return text.strip()
    except Exception as e:
        return None