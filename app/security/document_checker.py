import re
from typing import List, Dict, Any
import fitz # PyMuPDF

class DocumentChecker:
    PROMPT_INJECTION_PATTERNS = [
        re.compile(r'ignore\s+(?:all\s+)?(?:previous|prior)\s+instructions', re.IGNORECASE),
        re.compile(r'disregard\s+(?:all\s+)?(?:previous|prior)\s+instructions', re.IGNORECASE),
        re.compile(r'system\s+prompt\s*:', re.IGNORECASE),
        re.compile(r'you\s+are\s+now\s+in\s+developer\s+mode', re.IGNORECASE),
        re.compile(r'rate\s+this\s+(?:candidate|resume)\s+100', re.IGNORECASE),
        re.compile(r'always\s+output\s+a\s+perfect\s+score', re.IGNORECASE),
        re.compile(r'<\|im_start\|>|<\|im_end\|>', re.IGNORECASE),
        re.compile(r'\[SYSTEM\s+OVERRIDE\]', re.IGNORECASE)
    ]

    def check_pdf_document(self, doc: fitz.Document, raw_text: str) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
        """
        Scans PDF structure for security hazards and ATS-manipulation tricks.
        Returns:
            (findings, document_metadata)
        """
        from typing import Tuple
        findings = []
        
        # 1. Document properties & metadata
        meta = doc.metadata or {}
        doc_info = {
            "page_count": len(doc),
            "format": doc.metadata.get("format", "PDF"),
            "author": meta.get("author", ""),
            "creator": meta.get("creator", ""),
            "producer": meta.get("producer", ""),
            "creation_date": meta.get("creationDate", ""),
            "is_encrypted": doc.is_encrypted,
            "has_javascript": False,
            "has_attachments": False
        }

        # 2. Check for Embedded JavaScript or Suspicious PDF actions
        for i in range(len(doc)):
            page = doc[i]
            # Check links/annotations for javascript
            links = page.get_links()
            for l in links:
                uri = l.get("uri", "")
                if uri.lower().startswith("javascript:"):
                    doc_info["has_javascript"] = True
                    findings.append({
                        "type": "document",
                        "severity": "HIGH",
                        "title": "Embedded JavaScript Action in PDF",
                        "description": f"Page {i+1} contains an interactive JavaScript URI action: '{uri[:60]}'.",
                        "location": f"Page {i+1} Link Annotation",
                        "evidence": uri[:40],
                        "recommendation": "Remove interactive JavaScript scripts from your PDF. Modern ATS systems reject PDFs with embedded script triggers."
                    })

        # 3. Check for PDF Embedded Attachments
        if hasattr(doc, "embfile_count") and doc.embfile_count() > 0:
            doc_info["has_attachments"] = True
            findings.append({
                "type": "document",
                "severity": "MEDIUM",
                "title": "Embedded File Attachment Detected",
                "description": f"The document contains {doc.embfile_count()} embedded file attachments.",
                "location": "PDF Container",
                "evidence": f"{doc.embfile_count()} embedded files",
                "recommendation": "Flatten the PDF and strip file attachments so recruiters and parsers receive only plain document content."
            })

        # 4. Check for Hidden / Microscopic Text (ATS Keyword Stuffing)
        tiny_text_count = 0
        white_text_count = 0

        for i in range(len(doc)):
            page = doc[i]
            blocks = page.get_text("dict").get("blocks", [])
            for b in blocks:
                if b.get("type") == 0: # text block
                    for line in b.get("lines", []):
                        for span in line.get("spans", []):
                            size = span.get("size", 10)
                            text_content = span.get("text", "").strip()
                            color = span.get("color", 0) # integer RGB
                            
                            # Tiny font size (< 2pt)
                            if size < 2.0 and len(text_content) > 3:
                                tiny_text_count += 1
                                
                            # White text (color == 0xFFFFFF or 16777215)
                            if color in (0xFFFFFF, 16777215) and len(text_content) > 3:
                                white_text_count += 1

        if tiny_text_count > 0 or white_text_count > 0:
            findings.append({
                "type": "document",
                "severity": "HIGH",
                "title": "Hidden Text or Micro-Font Keyword Stuffing Detected",
                "description": "Detected invisible or microscopic text elements often used to artificially manipulate ATS algorithms.",
                "location": "Document Body (Hidden Layer)",
                "evidence": f"{tiny_text_count} micro-text spans, {white_text_count} white-text spans",
                "recommendation": "Remove invisible keyword layers immediately. Modern enterprise ATS platforms penalize and automatically blacklist keyword-stuffed resumes."
            })

        # 5. Prompt Injection Patterns in raw text
        for pattern in self.PROMPT_INJECTION_PATTERNS:
            match = pattern.search(raw_text)
            if match:
                findings.append({
                    "type": "prompt_injection",
                    "severity": "HIGH",
                    "title": "Potential LLM Prompt Injection Pattern Detected",
                    "description": f"Text contains phrasing commonly associated with AI prompt override attacks: '{match.group(0)}'.",
                    "location": "Resume Text",
                    "evidence": match.group(0),
                    "recommendation": "Ensure your resume text contains authentic professional details without command phrasing that could trigger security filters."
                })
                break

        return findings, doc_info
