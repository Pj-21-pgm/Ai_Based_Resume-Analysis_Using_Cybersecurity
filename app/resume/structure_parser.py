import re
from typing import Dict, List, Any

class StructureParser:
    SECTION_PATTERNS = {
        "summary": re.compile(r'^(?:summary|professional\s+summary|profile|about\s+me|career\s+objective)\b', re.IGNORECASE),
        "experience": re.compile(r'^(?:experience|work\s+experience|professional\s+experience|employment\s+history|work\s+history)\b', re.IGNORECASE),
        "education": re.compile(r'^(?:education|academic\s+background|qualifications|academic\s+history)\b', re.IGNORECASE),
        "skills": re.compile(r'^(?:skills|technical\s+skills|skills\s+&\s+abilities|core\s+competencies|technologies)\b', re.IGNORECASE),
        "projects": re.compile(r'^(?:projects|personal\s+projects|academic\s+projects|key\s+projects)\b', re.IGNORECASE),
        "certifications": re.compile(r'^(?:certifications|licenses|certifications\s+&\s+licenses|awards|honors)\b', re.IGNORECASE),
        "publications": re.compile(r'^(?:publications|research|papers)\b', re.IGNORECASE)
    }

    def parse_sections(self, raw_text: str) -> Dict[str, Any]:
        """
        Segment text into identified sections.
        """
        lines = [line.strip() for line in raw_text.split('\n') if line.strip()]
        detected_sections: Dict[str, List[str]] = {
            "header": [],
            "summary": [],
            "experience": [],
            "education": [],
            "skills": [],
            "projects": [],
            "certifications": [],
            "other": []
        }

        current_section = "header"

        for line in lines:
            if line.startswith("--- Page Break ---"):
                continue

            matched_sec = None
            # Check if line looks like a header (short, matches regex)
            if len(line.split()) <= 4 and len(line) < 40:
                for sec_name, pattern in self.SECTION_PATTERNS.items():
                    if pattern.match(line.rstrip(":")):
                        matched_sec = sec_name
                        break

            if matched_sec:
                current_section = matched_sec
            else:
                detected_sections[current_section].append(line)

        # Convert line lists to clean text blocks
        return {
            sec: "\n".join(content_lines)
            for sec, content_lines in detected_sections.items()
            if content_lines
        }
