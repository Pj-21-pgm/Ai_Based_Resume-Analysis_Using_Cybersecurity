import io
from typing import Dict, Any, List, Tuple
import fitz # PyMuPDF

class PDFExtractionError(Exception):
    pass

class PDFExtractor:
    @staticmethod
    def extract_from_bytes(pdf_bytes: bytes) -> Tuple[str, List[str], fitz.Document, Dict[str, Any]]:
        """
        Extracts raw text, embedded links, fitz Document object, and basic page stats.
        """
        try:
            doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        except Exception as e:
            raise PDFExtractionError("The uploaded file appears to be corrupted or is not a valid PDF document.")

        if doc.is_encrypted:
            doc.close()
            raise PDFExtractionError("The PDF document is password-protected and cannot be analyzed. Please remove the password and re-upload.")

        if len(doc) == 0:
            doc.close()
            raise PDFExtractionError("The PDF document contains 0 pages.")

        full_text_pages: List[str] = []
        links: List[str] = []

        for page_idx in range(len(doc)):
            page = doc[page_idx]
            page_text = page.get_text("text")
            full_text_pages.append(page_text)

            page_links = page.get_links()
            for l in page_links:
                uri = l.get("uri")
                if uri:
                    links.append(uri.strip())

        full_text = "\n\n--- Page Break ---\n\n".join(full_text_pages).strip()

        if len(full_text.strip()) < 20:
            # Document likely scanned image or blank
            raise PDFExtractionError(
                "Unable to extract readable text from this PDF. "
                "The file may be a scanned image without an embedded OCR text layer."
            )

        metadata = {
            "page_count": len(doc),
            "character_count": len(full_text),
            "word_count": len(full_text.split()),
            "links_count": len(links)
        }

        return full_text, links, doc, metadata
