import fitz
from pathlib import Path


class Ingestion():
    def load_pdf_text(self, pdf_bytes: str, filename) -> list[dict]:
        """
        Extract text page by page from a PDF.

        Returns:
            [
                {
                    "text": "...",
                    "page": 1,
                    "source": "annual_report.pdf"
                }
            ]
        """
       
        doc = fitz.open(stream = pdf_bytes, filetype='pdf')

        pages = []

        for page_index, page in enumerate(doc):
            text = page.get_text()

            if text.strip():
                pages.append(
                    {
                        "text": text,
                        "page": page_index + 1,
                        "source": filename,
                    }
                )

        return pages




