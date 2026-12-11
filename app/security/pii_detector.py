import re
from typing import List, Dict, Any

class PIIDetector:
    # Regex patterns
    EMAIL_PATTERN = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b')
    PHONE_PATTERN = re.compile(r'(?:\+?\d{1,3}[-.\s]?)?(?:\(?\d{2,4}\)?[-.\s]?)?\d{3,5}[-.\s]?\d{3,5}\b')
    
    # Sensitive Government IDs
    SSN_PATTERN = re.compile(r'\b(?!000|666|9\d{2})\d{3}-(?!00)\d{2}-(?!0000)\d{4}\b')
    AADHAAR_PATTERN = re.compile(r'\b[2-9]\d{3}\s\d{4}\s\d{4}\b')
    PAN_PATTERN = re.compile(r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b')
    CREDIT_CARD_PATTERN = re.compile(r'\b(?:4[0-9]{12}(?:[0-9]{3})?|5[1-5][0-9]{14}|3[47][0-9]{13}|6(?:011|5[0-9]{2})[0-9]{12})\b')
    
    # Date of Birth patterns
    DOB_PATTERN = re.compile(r'(?:dob|date\s+of\s+birth|born(?:\s+on)?|birthdate)[\s:]+(\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\w+\s+\d{1,2},?\s+\d{4})', re.IGNORECASE)
    
    # Full physical address indicators
    ADDRESS_KEYWORDS = re.compile(r'\b(?:apartment|apt|suite|ste|street|st\.|avenue|ave\.|road|rd\.|boulevard|blvd\.|lane|ln\.|drive|dr\.)\b', re.IGNORECASE)
    ZIP_CODE_PATTERN = re.compile(r'\b\d{5}(?:-\d{4})?\b|\b\d{6}\b') # US 5-digit or Indian 6-digit PIN

    @staticmethod
    def mask_email(email: str) -> str:
        parts = email.split('@')
        if len(parts) == 2:
            name, domain = parts
            masked_name = name[0] + "***" if len(name) > 1 else "***"
            return f"{masked_name}@{domain}"
        return "***@***"

    @staticmethod
    def mask_phone(phone: str) -> str:
        digits = re.sub(r'\D', '', phone)
        if len(digits) >= 4:
            return f"+** (***) ***-{digits[-4:]}"
        return "***-***-****"

    @staticmethod
    def mask_id(identifier: str) -> str:
        clean = identifier.replace(" ", "").replace("-", "")
        if len(clean) >= 4:
            return f"XXXX-XXXX-{clean[-4:]}"
        return "XXXX-XXXX-XXXX"

    def scan(self, text: str) -> List[Dict[str, Any]]:
        findings = []
        lines = text.split('\n')

        # 1. Government IDs & Financial Info (HIGH Severity)
        ssn_matches = self.SSN_PATTERN.findall(text)
        for ssn in set(ssn_matches):
            findings.append({
                "type": "pii",
                "severity": "HIGH",
                "title": "US Social Security Number (SSN) Pattern Detected",
                "description": "A 9-digit number matching a Social Security Number format was identified.",
                "location": "Contact / Personal Details",
                "evidence": self.mask_id(ssn),
                "recommendation": "Never include a Social Security Number on a resume. Remove it immediately to avoid identity theft."
            })

        aadhaar_matches = self.AADHAAR_PATTERN.findall(text)
        for aadhaar in set(aadhaar_matches):
            findings.append({
                "type": "pii",
                "severity": "HIGH",
                "title": "National ID (Aadhaar Number) Detected",
                "description": "A 12-digit number formatted like an Indian Aadhaar card was found.",
                "location": "Personal Information",
                "evidence": self.mask_id(aadhaar),
                "recommendation": "Remove government-issued identification numbers. Employers do not require this during initial screening."
            })

        pan_matches = self.PAN_PATTERN.findall(text)
        for pan in set(pan_matches):
            findings.append({
                "type": "pii",
                "severity": "HIGH",
                "title": "Tax Identifier (PAN Card) Pattern Detected",
                "description": "An alphanumeric code matching Indian Permanent Account Number (PAN) was found.",
                "location": "Personal Information",
                "evidence": self.mask_id(pan),
                "recommendation": "Tax numbers should not be displayed on resumes. Delete before submitting to job portals."
            })

        cc_matches = self.CREDIT_CARD_PATTERN.findall(text)
        for cc in set(cc_matches):
            findings.append({
                "type": "pii",
                "severity": "HIGH",
                "title": "Payment Card Number Pattern Detected",
                "description": "A sequence of numbers matching a major credit or debit card format was found.",
                "location": "Document Text",
                "evidence": self.mask_id(cc),
                "recommendation": "Remove all financial and banking identifiers from your resume immediately."
            })

        # 2. Date of Birth (MEDIUM Severity)
        dob_matches = self.DOB_PATTERN.findall(text)
        for dob in set(dob_matches):
            findings.append({
                "type": "pii",
                "severity": "MEDIUM",
                "title": "Exact Date of Birth Disclosed",
                "description": f"The document discloses your exact birth date ({dob}).",
                "location": "Personal Details",
                "evidence": "DOB: **/**/****",
                "recommendation": "Excluding your date of birth prevents age bias and lowers privacy exposure."
            })

        # 3. Full Physical Street Address (MEDIUM Severity)
        for i, line in enumerate(lines[:30]): # Check top header lines
            if self.ADDRESS_KEYWORDS.search(line) and self.ZIP_CODE_PATTERN.search(line):
                findings.append({
                    "type": "pii",
                    "severity": "MEDIUM",
                    "title": "Full Physical Street Address Detected",
                    "description": "A detailed street address with postal code was identified in the contact header.",
                    "location": f"Line {i+1} (Header)",
                    "evidence": "[Street Address Masked, Postal Code Included]",
                    "recommendation": "Replace your street address with just 'City, State' or 'City, Country' to protect home privacy."
                })
                break

        # 4. Standard Contact PII (LOW Severity - Educational/Hygiene Notice)
        phone_matches = self.PHONE_PATTERN.findall(text)
        valid_phones = [p for p in phone_matches if len(re.sub(r'\D', '', p)) >= 10]
        if len(valid_phones) > 0:
            findings.append({
                "type": "pii",
                "severity": "LOW",
                "title": "Direct Telephone Number Present",
                "description": "Phone number is visible. While standard for job applications, ensure you only use a dedicated job search number.",
                "location": "Header / Contact Info",
                "evidence": self.mask_phone(valid_phones[0]),
                "recommendation": "Consider using a Google Voice or dedicated virtual phone number when posting resumes on public boards."
            })

        email_matches = self.EMAIL_PATTERN.findall(text)
        if len(email_matches) > 0:
            findings.append({
                "type": "pii",
                "severity": "LOW",
                "title": "Personal Email Address Present",
                "description": "Direct email address is visible in the resume header.",
                "location": "Header / Contact Info",
                "evidence": self.mask_email(email_matches[0]),
                "recommendation": "Ensure your resume email address is professional and not linked to sensitive personal accounts."
            })

        return findings
