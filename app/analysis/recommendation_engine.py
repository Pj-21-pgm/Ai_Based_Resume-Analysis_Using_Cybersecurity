from typing import List, Dict, Any

class RecommendationEngine:
    def generate(
        self,
        security_findings: List[Dict[str, Any]],
        ats_data: Dict[str, Any],
        job_match_data: Dict[str, Any] = None,
        extracted_data: Dict[str, Any] = None
    ) -> List[Dict[str, Any]]:
        recs = []
        rec_idx = 1

        # 1. Security & Privacy Recommendations
        for f in security_findings:
            if f.get("severity") in ("HIGH", "MEDIUM"):
                cat = "Privacy" if f.get("type") == "pii" else ("Security" if f.get("type") in ("document", "prompt_injection") else "Links")
                recs.append({
                    "id": f"rec_{rec_idx}",
                    "category": cat,
                    "priority": f.get("severity", "MEDIUM"),
                    "title": f.get("title", "Security Recommendation"),
                    "description": f.get("recommendation", f.get("description", "")),
                    "action_label": "Review Finding"
                })
                rec_idx += 1

        # 2. Job Match Recommendations (if job description was provided)
        if job_match_data and job_match_data.get("missing_skills"):
            missing = job_match_data["missing_skills"]
            top_missing = missing[:3]
            recs.append({
                "id": f"rec_{rec_idx}",
                "category": "Job Match",
                "priority": "HIGH" if len(missing) > 2 else "MEDIUM",
                "title": f"Address Missing Core Skills: {', '.join(top_missing)}",
                "description": f"The target job description emphasizes {', '.join(top_missing)}. If you have coursework or projects involving these technologies, add them explicitly.",
                "action_label": "View Job Match"
            })
            rec_idx += 1

        # 3. ATS & Formatting Recommendations
        for issue in ats_data.get("issues", []):
            recs.append({
                "id": f"rec_{rec_idx}",
                "category": "ATS",
                "priority": "MEDIUM",
                "title": "ATS Optimization Opportunity",
                "description": issue,
                "action_label": "Review ATS Issue"
            })
            rec_idx += 1

        # 4. Low-priority link recommendations
        for f in security_findings:
            if f.get("severity") == "LOW" and f.get("type") == "url":
                recs.append({
                    "id": f"rec_{rec_idx}",
                    "category": "Links",
                    "priority": "LOW",
                    "title": f.get("title", "Update Link Protocol"),
                    "description": f.get("recommendation", ""),
                    "action_label": "Review Link"
                })
                rec_idx += 1

        # Sort by priority: HIGH, MEDIUM, LOW
        priority_order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
        recs.sort(key=lambda x: priority_order.get(x.get("priority", "LOW"), 3))

        return recs
