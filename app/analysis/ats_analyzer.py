from typing import Dict, Any, List

class ATSAnalyzer:
    ACTION_VERBS = {
        "built", "developed", "architected", "implemented", "designed", "optimized",
        "engineered", "led", "managed", "deployed", "scaled", "created", "reduced",
        "increased", "automated", "spearheaded", "improved", "launched", "delivered"
    }

    def analyze(
        self,
        raw_text: str,
        sections: Dict[str, Any],
        extracted_data: Dict[str, Any],
        pdf_metadata: Dict[str, Any],
        links: List[str]
    ) -> Dict[str, Any]:
        """
        Evaluates ATS score and structural compliance.
        """
        score = 100
        issues = []
        positive_checks = []

        # 1. Section Structure Check
        has_experience = bool(sections.get("experience") or extracted_data.get("experience"))
        has_education = bool(sections.get("education") or extracted_data.get("education"))
        has_skills = bool(sections.get("skills") or extracted_data.get("skills"))

        if not has_experience:
            score -= 20
            issues.append("Missing standard 'Experience' or 'Work History' section heading.")
        else:
            positive_checks.append("Standard professional experience section detected.")

        if not has_education:
            score -= 10
            issues.append("Missing standard 'Education' section heading.")
        else:
            positive_checks.append("Standard education section detected.")

        if not has_skills:
            score -= 15
            issues.append("Missing a dedicated 'Skills' section heading.")
        else:
            positive_checks.append("Dedicated skills section detected.")

        # 2. Contact details check
        email_present = bool(extracted_data.get("email"))
        phone_present = bool(extracted_data.get("phone"))

        if not email_present:
            score -= 10
            issues.append("No clearly parsed email address found in the contact header.")
        if not phone_present:
            score -= 5
            issues.append("No telephone number detected in the contact header.")

        # 3. GitHub / Portfolio link check
        has_github = any("github.com" in l.lower() for l in links) or ("github.com" in raw_text.lower())
        has_linkedin = any("linkedin.com" in l.lower() for l in links) or ("linkedin.com" in raw_text.lower())

        if not has_github and any("developer" in str(e).lower() or "engineer" in str(e).lower() for e in extracted_data.get("experience", [])):
            score -= 5
            issues.append("Missing explicit GitHub profile URL in contact header.")
        else:
            positive_checks.append("Professional profile link (GitHub/LinkedIn) identified.")

        # 4. Page length check
        page_count = pdf_metadata.get("page_count", 1)
        if page_count > 2:
            score -= 10
            issues.append(f"Resume is {page_count} pages long. For early-to-mid level roles, 1 to 2 pages is optimal for ATS parsers.")
        else:
            positive_checks.append(f"Optimal document length ({page_count} page{'s' if page_count > 1 else ''}).")

        # 5. Action verb coverage in experience
        exp_text = str(extracted_data.get("experience", "")).lower()
        found_verbs = [v for v in self.ACTION_VERBS if v in exp_text]
        if len(found_verbs) < 3:
            score -= 5
            issues.append("Limited strong action verbs in experience bullets (e.g. 'architected', 'optimized', 'deployed').")
        else:
            positive_checks.append(f"Strong action verbs utilized across experience items ({', '.join(found_verbs[:4])}).")

        # Formatting rating
        formatting_rating = "Excellent" if score >= 85 else ("Good" if score >= 70 else "Needs Work")
        keyword_coverage = "Strong" if len(extracted_data.get("skills", [])) >= 8 or len(found_verbs) >= 4 else "Moderate"
        structure_rating = "Good" if (has_experience and has_education and has_skills) else "Fair"

        return {
            "score": max(20, min(100, score)),
            "formatting": formatting_rating,
            "keyword_coverage": keyword_coverage,
            "section_structure": structure_rating,
            "issues": issues,
            "positive_checks": positive_checks
        }
