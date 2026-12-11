from typing import List, Dict, Any

class RiskEngine:
    def evaluate(self, findings: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Deterministic risk calculator synthesizing PII, URL, and Document findings
        into an explainable LOW, MEDIUM, or HIGH risk classification.
        """
        high_count = sum(1 for f in findings if f.get("severity") == "HIGH")
        medium_count = sum(1 for f in findings if f.get("severity") == "MEDIUM")
        low_count = sum(1 for f in findings if f.get("severity") == "LOW")

        if high_count > 0:
            overall_risk = "HIGH"
            summary_message = f"{high_count} high-severity security or privacy risk{'s' if high_count > 1 else ''} detected requiring immediate attention."
        elif medium_count >= 1:
            overall_risk = "MEDIUM"
            summary_message = f"{medium_count} moderate privacy or document concern{'s' if medium_count > 1 else ''} detected."
        else:
            overall_risk = "LOW"
            summary_message = "No critical security or privacy risks detected in this resume."

        # Category status breakdown
        pii_findings = [f for f in findings if f.get("type") == "pii"]
        url_findings = [f for f in findings if f.get("type") == "url"]
        doc_findings = [f for f in findings if f.get("type") in ("document", "prompt_injection")]

        privacy_status = "High-risk identifiers detected" if any(f["severity"] == "HIGH" for f in pii_findings) else (
            "Minor privacy exposures noted" if pii_findings else "No high-risk identifiers detected"
        )
        url_status = "Suspicious or non-standard URLs detected" if url_findings else "No suspicious URLs detected"
        document_status = "Document security flags detected" if doc_findings else "No suspicious document elements detected"

        return {
            "overall_risk": overall_risk,
            "summary_message": summary_message,
            "counts": {
                "high": high_count,
                "medium": medium_count,
                "low": low_count,
                "total": len(findings)
            },
            "subcategories": {
                "privacy_exposure": {
                    "status": "PASS" if not any(f["severity"] in ("HIGH", "MEDIUM") for f in pii_findings) else "WARN",
                    "text": privacy_status
                },
                "url_security": {
                    "status": "PASS" if not url_findings else "WARN",
                    "text": url_status
                },
                "document_security": {
                    "status": "PASS" if not doc_findings else "WARN",
                    "text": document_status
                }
            },
            "findings": findings
        }
