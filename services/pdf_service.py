from PyPDF2 import PdfReader
from utils.logger import logger


def get_pdf_text(pdf_docs):

    page_metadata = []

    for pdf in pdf_docs:
        reader = PdfReader(pdf)

        for i, page in enumerate(reader.pages):
            text = page.extract_text() or ""

            page_metadata.append({
                "text": text,
                "source": pdf.name,
                "page": i + 1
            })

    logger.info(f"Extracted {len(page_metadata)} pages")
    return page_metadata
