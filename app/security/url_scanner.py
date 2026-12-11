import re
from urllib.parse import urlparse
from typing import List, Dict, Any, Tuple

class URLScanner:
    URL_PATTERN = re.compile(
        r'(?:https?://|www\.)(?:[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}|\d{1,3}(?:\.\d{1,3}){3}(?::\d+)?)(?:/[^\s]*)?',
        re.IGNORECASE
    )
    
    SHORTENED_DOMAINS = {
        "bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", 
        "is.gd", "buff.ly", "cutt.ly", "rb.gy", "shorturl.at", "rebrand.ly"
    }
    
    TRUSTED_DOMAINS = {
        "github.com", "linkedin.com", "gitlab.com", "leetcode.com",
        "medium.com", "kaggle.com", "behance.net", "dribbble.com",
        "twitter.com", "x.com", "stackoverflow.com", "hashnode.dev"
    }

    IP_PATTERN = re.compile(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$')

    def extract_urls(self, text: str, pdf_links: List[str] = None) -> List[str]:
        found = set(self.URL_PATTERN.findall(text))
        if pdf_links:
            for l in pdf_links:
                if l and (l.startswith("http://") or l.startswith("https://")):
                    found.add(l.strip())
        
        # Normalize URLs (prepend https:// if starting with www.)
        normalized = []
        for u in found:
            clean = u.rstrip(".,;)\"'>")
            if clean.lower().startswith("www."):
                clean = "https://" + clean
            normalized.append(clean)
        return list(set(normalized))

    def scan(self, text: str, pdf_links: List[str] = None) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
        """
        Returns:
            (findings, url_inventory)
        """
        urls = self.extract_urls(text, pdf_links)
        findings = []
        inventory = []

        for url in urls:
            try:
                parsed = urlparse(url)
                domain = parsed.netloc.lower()
                host_only = domain.split(':')[0]
                is_https = parsed.scheme.lower() == "https"
                is_shortened = host_only in self.SHORTENED_DOMAINS
                is_ip = bool(self.IP_PATTERN.match(host_only))
                is_trusted = any(host_only == td or host_only.endswith("." + td) for td in self.TRUSTED_DOMAINS)

                reputation = "trusted" if is_trusted else ("suspicious" if (is_shortened or is_ip) else "unverified")
                risk = "HIGH" if is_ip else ("MEDIUM" if is_shortened else ("LOW" if not is_https else "CLEAN"))

                inventory.append({
                    "url": url,
                    "domain": domain,
                    "https": is_https,
                    "shortened": is_shortened,
                    "domain_reputation": reputation,
                    "risk": risk
                })

                # Findings generation
                if is_ip:
                    findings.append({
                        "type": "url",
                        "severity": "HIGH",
                        "title": "Raw IP Address URL in Resume",
                        "description": f"URL '{url}' points directly to a numeric IP address rather than a verified domain name.",
                        "location": "Projects / Links",
                        "evidence": url,
                        "recommendation": "Never link to raw IP addresses. Host personal projects on named domain providers (e.g. GitHub Pages, Vercel, Netlify)."
                    })

                elif is_shortened:
                    findings.append({
                        "type": "url",
                        "severity": "MEDIUM",
                        "title": "Shortened URL Detected",
                        "description": f"Shortened link '{url}' disguises the final destination and triggers security alerts in applicant screening filters.",
                        "location": "Links / Profiles",
                        "evidence": url,
                        "recommendation": "Replace URL shorteners with direct, transparent links (e.g. your full GitHub or portfolio profile URL)."
                    })

                elif not is_https:
                    findings.append({
                        "type": "url",
                        "severity": "LOW",
                        "title": "Insecure HTTP Protocol Link",
                        "description": f"The link '{url}' uses unencrypted HTTP instead of secure HTTPS.",
                        "location": "Links",
                        "evidence": url,
                        "recommendation": "Upgrade all portfolio links to HTTPS to ensure recruiter browser warnings are not triggered."
                    })

            except Exception:
                continue

        return findings, inventory
