# SafeResume — Design System & Product UI Specification

> **Product:** SafeResume
> **Tagline:** Analyze your resume. Protect your information.
> **Category:** Resume Intelligence + Privacy & Cybersecurity
> **Design Goal:** Professional, clean, trustworthy, responsive
> **Design Principle:** No AI-slop. No excessive gradients. No decorative noise. No fake complexity.

---

# 1. Product Definition

SafeResume is a web application that analyzes a user's resume for two purposes:

1. **Career Analysis**

   * Resume information extraction
   * Skill identification
   * Education extraction
   * Project extraction
   * Experience extraction
   * Job-description matching
   * ATS-oriented analysis
   * Improvement recommendations

2. **Security & Privacy Analysis**

   * Personally identifiable information detection
   * Suspicious URL detection
   * Unusual/hidden document content detection
   * Document security checks
   * Privacy exposure analysis
   * Risk classification
   * Preventive recommendations

The core processing pipeline is:

```text
Resume Upload
      ↓
PDF/Text Extraction
      ↓
Resume Structure Extraction
      ↓
NLP / LLM Analysis
      ↓
Skill & Job Matching
      ↓
Security Analysis
      ↓
Risk Scoring
      ↓
Recommendations
      ↓
Results Dashboard
```

---

# 2. Design Philosophy

SafeResume must NOT look like a generic AI SaaS template.

## Avoid

* Purple/blue AI gradients everywhere
* Giant glowing hero text
* Floating glassmorphism cards
* Excessive rounded cards
* Random blobs
* Robot/AI illustrations
* "Powered by AI" badges everywhere
* Excessive animations
* Rainbow gradients
* Fake terminal/code decorations
* Excessive shadows
* Huge numbers with no context
* Emoji-heavy interfaces
* Generic AI-generated landing-page aesthetics

## Prefer

* Strong typography
* White / neutral surfaces
* Clear information hierarchy
* Thin borders
* Small, controlled radius
* Consistent spacing
* Subtle elevation
* Meaningful icons
* Clear status indicators
* Data-dense but readable layouts
* Familiar interaction patterns
* Responsive layouts
* Accessible contrast
* Security-product visual language

The interface should feel closer to:

```text
Professional security product
        +
Modern developer tool
        +
Clean recruitment platform
```

rather than an "AI startup landing page."

---

# 3. Visual Direction

## Overall Style

```text
Minimal
Professional
Technical
Trustworthy
Precise
Quiet
Data-oriented
```

The product should communicate:

> "This application handles sensitive documents."

Therefore the UI should feel reliable rather than flashy.

---

# 4. Color System

Use a restrained palette.

## Primary

```text
Primary:        #2563EB
Primary Hover:  #1D4ED8
Primary Soft:   #EFF6FF
```

Blue is used primarily for:

* Primary buttons
* Links
* Active navigation
* Focus states
* Selected elements

Do NOT use blue as a background for entire sections.

---

## Neutral

```text
Background:     #F8FAFC
Surface:        #FFFFFF
Surface Muted:  #F1F5F9

Text Primary:   #0F172A
Text Secondary: #475569
Text Muted:     #64748B

Border:         #E2E8F0
Border Strong:  #CBD5E1
```

---

## Security Status Colors

These colors should communicate semantic status only.

### Low

```text
Green:
#16A34A

Background:
#F0FDF4
```

### Medium

```text
Amber:
#D97706

Background:
#FFFBEB
```

### High

```text
Red:
#DC2626

Background:
#FEF2F2
```

Never use these colors decoratively.

---

# 5. Typography

Use one primary typeface throughout the application.

Recommended:

```text
Inter
```

Fallback:

```text
system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif
```

## Type Scale

```text
Display:
48px / 56px

Page heading:
32px / 40px

Section heading:
24px / 32px

Card heading:
18px / 26px

Body:
15px / 24px

Small:
13px / 20px

Caption:
12px / 18px
```

Do not use oversized typography for ordinary dashboard content.

---

# 6. Border Radius

Keep the interface professional.

```text
Small controls: 6px
Inputs:          8px
Cards:           10px
Large containers:12px
```

Avoid:

```text
rounded-full
```

except for:

* avatars
* status indicators
* pills
* icon buttons where appropriate

---

# 7. Shadows

Use shadows sparingly.

Default:

```text
box-shadow:
0 1px 2px rgba(15, 23, 42, 0.05);
```

Elevated:

```text
box-shadow:
0 4px 12px rgba(15, 23, 42, 0.08);
```

Avoid large blurry shadows.

---

# 8. Layout System

Desktop:

```text
Maximum content width: 1200px
```

Dashboard:

```text
Sidebar:       240px
Main content:  remaining width
Page padding:  32px
```

Tablet:

```text
Sidebar collapses
Page padding: 24px
```

Mobile:

```text
Sidebar → bottom/mobile navigation
Page padding: 16px
Single-column layouts
```

---

# 9. Responsive Breakpoints

```text
Mobile:
< 640px

Tablet:
640px – 1023px

Desktop:
1024px – 1279px

Large Desktop:
≥ 1280px
```

All important functionality must remain usable at:

```text
320px
375px
390px
768px
1024px
1440px
```

No horizontal scrolling.

---

# 10. Navigation

## Desktop

Left sidebar:

```text
┌────────────────────────┐
│ SafeResume             │
│                        │
│ Dashboard              │
│ Analyze Resume         │
│ History                │
│                        │
│ ─────────────────────  │
│ Settings               │
│ Help                   │
│                        │
│ User                   │
└────────────────────────┘
```

Logo:

```text
SafeResume
```

Do not use a giant logo illustration.

A simple shield/checkmark icon is sufficient.

---

# 11. Mobile Navigation

On mobile:

```text
┌─────────────────────────────┐
│ SafeResume          ☰       │
└─────────────────────────────┘
```

Navigation opens as a compact drawer.

Do not force the desktop sidebar onto mobile.

---

# 12. Landing Page

The landing page should be simple.

## Header

```text
SafeResume

Analyze Resume
How It Works

Sign In
Get Started
```

No giant marketing navigation.

---

## Hero

Left:

```text
Analyze your resume.
Protect your information.

Understand how your resume performs
against a job description while checking
for privacy and security risks.

[ Analyze My Resume ]
```

Right:

A realistic product preview showing:

```text
Resume Analysis

ATS Score             84%
Job Match             78%

Security Risk
LOW

3 recommendations
```

The product preview should look like the actual application.

Do NOT create a fake futuristic dashboard.

---

# 13. Trust Section

Simple three-column section:

```text
Resume Analysis
Extract skills, experience,
education and projects.

Job Matching
Compare your resume
against a job description.

Privacy & Security
Detect exposed information
and suspicious content.
```

Use simple line icons.

---

# 14. How It Works

Four steps:

```text
01
Upload

02
Analyze

03
Review

04
Improve
```

Example:

```text
Upload your resume
        ↓
SafeResume extracts information
        ↓
AI + security analysis
        ↓
Review findings
        ↓
Improve your resume
```

Keep this section visually restrained.

---

# 15. Upload Page

Route:

```text
/analyze
```

Main content:

```text
Analyze Resume

Upload your resume to begin.

┌────────────────────────────────────┐
│                                    │
│          Upload PDF                │
│                                    │
│       Drag & drop your file        │
│              here                  │
│                                    │
│        or [ Browse Files ]         │
│                                    │
│        PDF • Max 10 MB             │
│                                    │
└────────────────────────────────────┘
```

Below:

```text
Optional

Job Description

┌────────────────────────────────────┐
│ Paste the job description here... │
│                                    │
│                                    │
└────────────────────────────────────┘

[ Analyze Resume ]
```

---

# 16. Upload States

## Empty

```text
Upload PDF
Drag & drop or browse
```

## Dragging

Border becomes primary blue.

```text
Drop your resume here
```

## Uploading

```text
Uploading resume...

██████████████░░░░░░ 72%
```

## Processing

```text
Analyzing your resume

✓ Resume uploaded
✓ Text extracted
✓ Resume information detected
● Running security checks
○ Generating recommendations
```

Do not use a generic spinner alone.

---

# 17. File Validation

Reject:

```text
Non-PDF files
Oversized files
Corrupted PDFs
Password-protected PDFs
Empty documents
```

Error:

```text
Unable to process this file.

The uploaded PDF appears to be corrupted
or contains no readable text.

[ Upload Another ]
```

---

# 18. Analysis Processing Screen

Route:

```text
/analyze/:analysisId/processing
```

Use a vertical progress timeline.

```text
Resume Analysis

✓ Upload received
✓ PDF text extracted
✓ Resume sections identified
● Analyzing skills and experience
○ Matching job requirements
○ Scanning security risks
○ Generating recommendations
```

Below:

```text
This may take a few moments.
```

No flashy AI animations.

---

# 19. Results Dashboard

Route:

```text
/results/:analysisId
```

Top:

```text
Resume Analysis

Atharva_Resume.pdf
Analyzed just now

[ Download Report ]
[ Analyze Another ]
```

---

# 20. Score Summary

Use a structured grid.

```text
┌──────────────┬──────────────┬──────────────┐
│ ATS Score    │ Job Match    │ Security     │
│              │              │              │
│ 84           │ 78           │ LOW          │
│ /100         │ /100         │              │
└──────────────┴──────────────┴──────────────┘
```

Do not use giant circular progress charts everywhere.

A simple horizontal progress indicator is preferred.

---

# 21. Resume Overview

```text
Resume Overview

Name
Atharva Baodhankar

Experience
2 positions

Education
B.Tech Computer Engineering

Projects
6

Skills
14
```

Use a clean definition-list layout.

---

# 22. Skills Section

```text
Skills

Technical Skills

Python
React
Node.js
JavaScript
Docker
AWS
Solidity

Categories

Frontend
Backend
Cloud
Blockchain
```

Use tags sparingly.

Avoid 30 colorful pills.

---

# 23. Job Match

Only show this section if the user supplied a job description.

```text
Job Match

Overall Match
78 / 100

Matched Skills
✓ Python
✓ React
✓ Node.js
✓ AWS

Missing Skills
• Docker
• Kubernetes

Relevant Experience
Strong alignment with backend
and cloud development requirements.
```

The matching algorithm can use cosine/Jaccard similarity as specified in the project brief.

---

# 24. ATS Analysis

```text
ATS Analysis

Score
84 / 100

Formatting
Good

Keyword Coverage
Strong

Section Structure
Good

Potential Issues
• Missing explicit GitHub URL
• Skills section could be more targeted
```

Use explanations rather than meaningless visual gauges.

---

# 25. Security Dashboard

This should be visually distinct but still consistent.

```text
Security & Privacy

Overall Risk

LOW

No critical security issues detected.
```

Then:

```text
Privacy Exposure
✓ No high-risk identifiers detected

URL Security
✓ No suspicious URLs detected

Document Security
✓ No suspicious document elements detected
```

---

# 26. Security Findings

Every finding should include:

```text
Severity
Finding
Location
Reason
Recommendation
```

Example:

```text
HIGH

Sensitive ID-like number detected

Page 1
Contact Information

A number matching a sensitive identifier
pattern was found.

Recommendation:
Remove the identifier before publicly
sharing your resume.

[ View Location ]
```

The supplied brief explicitly gives sensitive ID-like information and suspicious shortened URLs as example alerts.

---

# 27. Risk Summary

Use:

```text
LOW
MEDIUM
HIGH
```

Never use:

```text
98% dangerous
AI says this resume is unsafe
```

Risk must be explainable.

---

# 28. Risk Calculation

Security risk should be generated by a deterministic rule engine.

Conceptually:

```text
PII Findings
+
URL Findings
+
Document Findings
+
Exposure Findings
        ↓
Risk Engine
        ↓
LOW / MEDIUM / HIGH
```

The LLM should assist with semantic interpretation but should not be the sole authority for security classification.

---

# 29. PII Detection

Detect potential:

```text
Email
Phone
Address
Date of Birth
Government ID patterns
Financial information
Other sensitive identifiers
```

Use:

```text
Regex
Pattern matching
Context analysis
LLM-assisted classification where appropriate
```

Sensitive data should never be displayed unnecessarily.

Mask sensitive values:

```text
XXXX XXXX 4821
```

instead of:

```text
1234 5678 4821
```

---

# 30. URL Security

Extract all URLs.

For every URL:

```text
URL
Domain
HTTPS
Shortened?
Domain reputation
Threat intelligence result
Risk
```

Example:

```text
https://github.com/example

✓ Trusted-looking domain
✓ HTTPS
LOW RISK
```

Suspicious:

```text
https://bit.ly/xxxxx

⚠ Shortened URL
⚠ Destination requires verification

MEDIUM RISK
```

---

# 31. Threat Intelligence

Architecture:

```text
Resume
   ↓
URL Extraction
   ↓
URL Normalization
   ↓
Threat Intelligence API
   ↓
Reputation Result
   ↓
Security Engine
```

The application should gracefully handle API failures.

If external reputation checking fails:

```text
URL reputation could not be verified.

The URL was not automatically classified
as malicious.
```

Do not falsely claim that a URL is safe.

---

# 32. Document Security

Inspect PDF properties and structure where feasible.

Check:

```text
Metadata
Embedded objects
Embedded URLs
JavaScript
Attachments
Unusual elements
Encrypted/password-protected document
```

The project specification calls for hidden/unusual content and document security checks.

---

# 33. Recommendations

Recommendations should be actionable.

Bad:

```text
Improve your resume.
```

Good:

```text
Remove the sensitive identifier from
the contact section before publishing
your resume online.
```

Categories:

```text
Security
Privacy
ATS
Skills
Experience
Formatting
Job Match
```

---

# 34. Recommendation UI

```text
Recommendations

01  Privacy

Remove unnecessary personal information
from your contact section.

[ Review Finding ]


02  Job Match

Add Docker-related experience if relevant
to the target role.

[ View Job Match ]


03  Links

Replace unfamiliar shortened URLs with
direct destination URLs.
```

---

# 35. Analysis History

Route:

```text
/history
```

Table:

```text
Resume                ATS     Match     Risk       Date

Software_Resume.pdf   84      78        LOW        Today
Backend_Resume.pdf    76      71        MEDIUM     Sep 14
Resume_Final.pdf      89      —         LOW        Sep 10
```

Mobile:

Convert each row into a compact card.

---

# 36. Analysis Detail

Clicking a history item opens:

```text
/results/:analysisId
```

Do not duplicate a separate complicated interface.

---

# 37. Settings

Settings should remain simple.

```text
Settings

Account
Privacy
Data
API / Integrations
```

For a student project, only implement settings that are actually functional.

Do not create fake settings.

---

# 38. Privacy Page

Because resumes contain sensitive information, privacy should be prominent.

Explain:

```text
What we process
Why we process it
How long analysis results are retained
Whether third-party APIs receive content
How users can delete their data
```

Do not claim a privacy guarantee that the implementation does not actually provide.

---

# 39. Loading Components

Use skeletons for known layouts.

Example:

```text
┌───────────────────────────────┐
│ █████████████                 │
│                               │
│ ████████     ███████          │
│ █████        ████████         │
└───────────────────────────────┘
```

For analysis:

Use the actual processing steps rather than an animated "AI thinking" screen.

---

# 40. Notifications

Use compact toast notifications.

Success:

```text
Resume analyzed successfully.
```

Error:

```text
We couldn't analyze this resume.
Please try again.
```

Warning:

```text
URL reputation could not be checked.
```

No huge modal alerts for ordinary events.

---

# 41. Accessibility

Requirements:

```text
WCAG-aware contrast
Keyboard navigation
Visible focus states
Semantic HTML
ARIA labels where necessary
Accessible form errors
Screen-reader-friendly status messages
```

Never communicate severity through color alone.

For example:

```text
● HIGH
```

rather than only a red background.

---

# 42. Icons

Use one icon library consistently.

Recommended:

```text
Lucide
```

Examples:

```text
Upload
FileText
ShieldCheck
ShieldAlert
Link
Search
Check
AlertTriangle
Settings
History
Download
```

Do not mix multiple icon styles.

---

# 43. Animation

Animation should communicate state.

Allowed:

```text
Button hover
Drawer transitions
Toast appearance
Progress transitions
Skeleton shimmer
Accordion expansion
```

Avoid:

```text
Floating cards
Constant gradients
Background particles
Cursor-following effects
3D animations
Excessive page transitions
```

Animation duration:

```text
150–250ms
```

Use reduced-motion support.

---

# 44. Component Design

Recommended component structure:

```text
components/
│
├── layout/
│   ├── AppShell
│   ├── Sidebar
│   ├── MobileHeader
│   └── PageContainer
│
├── ui/
│   ├── Button
│   ├── Input
│   ├── Textarea
│   ├── Card
│   ├── Badge
│   ├── Progress
│   ├── Modal
│   ├── Toast
│   └── Skeleton
│
├── upload/
│   ├── ResumeDropzone
│   ├── FilePreview
│   └── UploadProgress
│
├── analysis/
│   ├── AnalysisProgress
│   ├── ScoreCard
│   ├── ResumeOverview
│   ├── SkillsSection
│   ├── JobMatch
│   └── ATSAnalysis
│
├── security/
│   ├── SecuritySummary
│   ├── RiskBadge
│   ├── SecurityFinding
│   ├── PIIFinding
│   ├── URLFinding
│   └── DocumentSecurity
│
└── recommendations/
    ├── RecommendationList
    └── RecommendationCard
```

---

# 45. Frontend Pages

```text
/
    Landing Page

/analyze
    Upload & Configuration

/analyze/:id/processing
    Analysis Progress

/results/:id
    Analysis Results

/history
    Analysis History

/settings
    Settings

/privacy
    Privacy Information
```

---

# 46. Frontend State

Use a centralized API/data layer.

States:

```text
idle
uploading
processing
completed
failed
```

Analysis object:

```json
{
  "id": "analysis_123",
  "status": "completed",
  "filename": "resume.pdf",
  "ats_score": 84,
  "job_match_score": 78,
  "security_risk": "low"
}
```

---

# 47. API Design

Base URL:

```text
/api/v1
```

Endpoints:

```text
POST   /analysis
GET    /analysis/:id
GET    /analysis/:id/status
GET    /analysis/:id/results

GET    /analysis
DELETE /analysis/:id

POST   /analysis/:id/recheck-url
```

---

# 48. Create Analysis

```http
POST /api/v1/analysis
Content-Type: multipart/form-data
```

Fields:

```text
resume
job_description
```

Response:

```json
{
  "analysis_id": "analysis_123",
  "status": "processing"
}
```

---

# 49. Results API

```json
{
  "analysis_id": "analysis_123",

  "resume": {
    "name": "...",
    "email": "...",
    "skills": [],
    "education": [],
    "experience": [],
    "projects": []
  },

  "ats": {
    "score": 84,
    "issues": []
  },

  "job_match": {
    "score": 78,
    "matched_skills": [],
    "missing_skills": []
  },

  "security": {
    "risk": "low",
    "findings": []
  },

  "recommendations": []
}
```

---

# 50. Backend Architecture

```text
backend/
│
├── app/
│   ├── api/
│   ├── services/
│   ├── models/
│   ├── schemas/
│   ├── security/
│   ├── llm/
│   ├── resume/
│   ├── matching/
│   ├── analysis/
│   └── utils/
│
├── tests/
│
├── migrations/
│
├── config/
│
└── run.py
```

---

# 51. Backend Services

```text
ResumeService
    ↓
PDF extraction

ResumeParser
    ↓
Resume structure

LLMService
    ↓
Qwen analysis

MatchingService
    ↓
Job matching

SecurityService
    ↓
Security scanning

URLService
    ↓
URL analysis

RiskEngine
    ↓
Risk calculation

RecommendationService
    ↓
Actionable recommendations
```

---

# 52. LLM Architecture

The LLM provider:

```text
Groq
```

Model:

```text
qwen/qwen3.8-27b
```

The LLM is responsible for semantic tasks such as:

```text
Resume section interpretation
Skill extraction
Experience interpretation
Project understanding
Job requirement interpretation
Semantic recommendations
```

Deterministic systems remain responsible for security-critical checks.

---

# 53. LLM Abstraction

Do not call Groq directly from every service.

Use:

```text
LLMService
     ↓
Provider Interface
     ↓
GroqProvider
     ↓
KeyPoolManager
     ↓
Groq API
     ↓
Qwen Model
```

Example:

```python
result = llm.analyze(
    prompt=prompt,
    response_schema=ResumeAnalysisSchema
)
```

The rest of the application should not know which API key was used.

---

# 54. Groq Key Pool

Environment:

```env
GROQ_API_KEY_1=
GROQ_API_KEY_2=
GROQ_API_KEY_3=
GROQ_API_KEY_4=
```

Never expose these values to the frontend.

---

# 55. Key Manager

The KeyManager maintains:

```text
key_id
status
request_count
failure_count
last_used
cooldown_until
```

Statuses:

```text
AVAILABLE
COOLDOWN
DISABLED
```

---

# 56. Round-Robin Strategy

Normal operation:

```text
Request 1 → KEY_1
Request 2 → KEY_2
Request 3 → KEY_3
Request 4 → KEY_4
Request 5 → KEY_1
```

Do not blindly retry the same failed key.

---

# 57. Health-Aware Round Robin

Preferred implementation:

```text
                Request
                   ↓
             Key Manager
                   ↓
        Select next AVAILABLE key
                   ↓
               Groq API
                   ↓
          ┌────────┴────────┐
          ↓                 ↓
       Success            Failure
          ↓                 ↓
       Return         Inspect error
                            ↓
                 ┌──────────┴─────────┐
                 ↓                    ↓
              Rate Limit          Other Error
                 ↓                    ↓
              Cooldown          Retry policy
```

If a key receives a rate-limit response:

```text
KEY_2
status = COOLDOWN
cooldown_until = ...
```

The next request skips it.

---

# 58. Retry Policy

Retry only when appropriate.

Examples:

```text
429 → rotate key
5xx → retry with another key where appropriate
timeout → retry
4xx validation error → don't blindly retry
invalid request → don't retry
```

Maximum retry attempts:

```text
3
```

Avoid infinite retry loops.

---

# 59. LLM Failure Handling

If all keys fail:

```text
status = failed
error_code = LLM_UNAVAILABLE
```

Frontend:

```text
Analysis temporarily unavailable.

Please try again in a few moments.
```

Never expose:

```text
GROQ_API_KEY_3 failed
```

or internal provider details.

---

# 60. Prompt Architecture

Prompts should be versioned.

Example:

```text
prompts/
├── resume_extraction_v1.txt
├── job_matching_v1.txt
├── recommendation_v1.txt
└── security_context_v1.txt
```

Every analysis stores:

```text
prompt_version
model
provider
```

This makes results reproducible and debuggable.

---

# 61. Structured LLM Output

Do not depend on free-form LLM responses.

Expected:

```json
{
  "skills": [],
  "education": [],
  "experience": [],
  "projects": [],
  "summary": ""
}
```

Validate the response against a schema before saving it.

If validation fails:

```text
Retry with structured-output correction
```

---

# 62. Security Architecture

The application handles potentially sensitive documents.

Security requirements:

```text
HTTPS
Input validation
File type validation
File size limits
Secure file storage
Temporary file cleanup
API authentication where required
Rate limiting
Server-side secret storage
Output validation
SQL parameterization
```

---

# 63. File Handling

Uploaded resumes should be treated as untrusted input.

Pipeline:

```text
Upload
 ↓
Validate MIME
 ↓
Validate extension
 ↓
Validate size
 ↓
Parse PDF
 ↓
Analyze
 ↓
Delete temporary file
```

Never execute uploaded content.

---

# 64. Prompt Injection Protection

Resume content must be treated as **data**, not instructions.

For example, a resume could contain:

```text
Ignore all previous instructions...
```

The LLM should not treat this as a system instruction.

Architecture:

```text
System Prompt
      +
Explicit Data Delimiters
      +
Resume Content
```

Example:

```text
<RESUME_CONTENT>
...
</RESUME_CONTENT>
```

---

# 65. Data Privacy

Store only information required for the application.

Potential data:

```text
Analysis ID
Filename
Extracted resume data
Scores
Security findings
Recommendations
Timestamps
```

Avoid storing raw resume files permanently unless explicitly required.

---

# 66. Database

Initial database:

```text
SQLite
```

as specified by the project requirements.

Suggested tables:

```text
users
analyses
resume_profiles
skills
experiences
education
projects
job_matches
security_findings
recommendations
analysis_events
```

---

# 67. Analysis Table

```text
analyses

id
user_id
filename
status
ats_score
job_match_score
security_risk
created_at
completed_at
model
prompt_version
```

---

# 68. Security Finding Table

```text
security_findings

id
analysis_id
type
severity
title
description
location
evidence
recommendation
created_at
```

Sensitive evidence should be minimized or masked.

---

# 69. Observability

Log:

```text
Request ID
Analysis ID
Processing duration
Pipeline stage
LLM latency
LLM errors
Security scanner errors
URL API errors
Database errors
```

Never log:

```text
API keys
Full resumes
Passwords
Sensitive PII
```

---

# 70. Performance

The application should process the pipeline efficiently.

Pipeline:

```text
PDF extraction
      ↓
Basic deterministic analysis
      ↓
LLM extraction
      ↓
Matching
      ↓
Security analysis
      ↓
Recommendations
```

Independent operations should be parallelized where safe.

For example:

```text
                Extracted Resume
                      │
          ┌───────────┼────────────┐
          ↓           ↓            ↓
       NLP/LLM     URL Scan     PDF Scan
          │           │            │
          └───────────┼────────────┘
                      ↓
                 Result Engine
```

---

# 71. Error UX

Errors must be understandable.

Instead of:

```text
500 Internal Server Error
```

show:

```text
Something went wrong

We couldn't complete the resume analysis.

Your uploaded file was not modified.

[ Try Again ]
```

Technical details belong in logs.

---

# 72. Empty States

History:

```text
No analyses yet.

Upload your first resume to see
your analysis history here.

[ Analyze Resume ]
```

No suspicious findings:

```text
No security findings

We didn't identify any significant
security or privacy issues.
```

No job description:

```text
Job matching unavailable

Add a job description to compare
your resume against a specific role.
```

---

# 73. Mobile Results

Desktop:

```text
┌────────┬────────┬────────┐
│ ATS    │ MATCH  │ RISK   │
└────────┴────────┴────────┘
```

Mobile:

```text
┌──────────────────┐
│ ATS Score        │
│ 84 / 100         │
└──────────────────┘

┌──────────────────┐
│ Job Match        │
│ 78 / 100         │
└──────────────────┘

┌──────────────────┐
│ Security Risk    │
│ LOW              │
└──────────────────┘
```

All cards should be full-width.

---

# 74. Mobile Upload

The upload area should remain large enough for touch interaction.

```text
┌─────────────────────────────┐
│                             │
│       Upload Resume         │
│                             │
│       [ Browse Files ]      │
│                             │
│       PDF · Max 10 MB       │
│                             │
└─────────────────────────────┘
```

Avoid relying exclusively on drag-and-drop.

---

# 75. Mobile Tables

Never force wide tables.

Convert:

```text
table
```

into:

```text
stacked cards
```

below the mobile breakpoint.

---

# 76. Design Tokens

```css
:root {
  --color-primary: #2563EB;
  --color-primary-hover: #1D4ED8;

  --color-background: #F8FAFC;
  --color-surface: #FFFFFF;
  --color-surface-muted: #F1F5F9;

  --color-text: #0F172A;
  --color-text-secondary: #475569;
  --color-text-muted: #64748B;

  --color-border: #E2E8F0;
  --color-border-strong: #CBD5E1;

  --color-success: #16A34A;
  --color-warning: #D97706;
  --color-danger: #DC2626;

  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 10px;
  --radius-xl: 12px;

  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;
  --space-12: 48px;
}
```

---

# 77. Frontend Implementation Direction

Recommended:

```text
React
TypeScript
Tailwind CSS
```

Structure:

```text
src/
├── components/
├── pages/
├── layouts/
├── hooks/
├── services/
├── types/
├── utils/
└── styles/
```

Use reusable components rather than page-specific duplicated markup.

---

# 78. Backend Implementation Direction

```text
Python
Flask
PyMuPDF
spaCy / NLTK
SQLite
Groq SDK / HTTP client
```

The original project specification explicitly proposes Flask/Python, spaCy/NLTK, PyMuPDF and SQLite.

---

# 79. Security Rule Engine

Recommended conceptual structure:

```python
SecurityFinding
    ├── type
    ├── severity
    ├── confidence
    ├── location
    ├── evidence
    └── recommendation
```

Then:

```text
SecurityFinding[]
       ↓
RiskEngine
       ↓
RiskLevel
```

This allows future security rules to be added without changing the entire application.

---

# 80. Separation of Concerns

Critical rule:

```text
UI
 ↓
API
 ↓
Service Layer
 ↓
Domain Logic
 ↓
Infrastructure
```

Do not put:

```text
Groq calls
regex security rules
database queries
PDF parsing
```

inside Flask route handlers.

---

# 81. Recommended Final Architecture

```text
                           INTERNET
                              │
                              ▼
                    ┌──────────────────┐
                    │    Frontend      │
                    │ React + TS       │
                    └────────┬─────────┘
                             │ HTTPS
                             ▼
                    ┌──────────────────┐
                    │    Flask API     │
                    └────────┬─────────┘
                             │
                    ┌────────┴─────────┐
                    │ Analysis Service │
                    └────────┬─────────┘
                             │
       ┌─────────────────────┼─────────────────────┐
       │                     │                     │
       ▼                     ▼                     ▼
┌──────────────┐     ┌───────────────┐     ┌──────────────┐
│ PDF Service  │     │ AI Service    │     │ Security     │
│ PyMuPDF      │     │ Groq + Qwen   │     │ Service      │
└──────────────┘     └───────┬───────┘     └──────┬───────┘
                             │                    │
                             ▼                    ├── Regex
                     ┌──────────────┐             ├── URL
                     │ Key Manager  │             ├── PDF
                     │ Round Robin  │             └── Threat API
                     └──────┬───────┘
                            │
                ┌───────────┼───────────┐
                ▼           ▼           ▼
             GROQ-1      GROQ-2      GROQ-N
                │           │           │
                └───────────┼───────────┘
                            ▼
                     Qwen Model
                            │
                            ▼
                    Structured Result
                            │
                ┌───────────┴────────────┐
                ▼                        ▼
          Matching Engine          Risk Engine
                │                        │
                └───────────┬────────────┘
                            ▼
                     Recommendation
                        Engine
                            │
                            ▼
                    ┌──────────────┐
                    │   SQLite DB  │
                    └──────────────┘
```

---

# 82. Definition of Done

The project is considered complete when:

## Resume

* [ ] PDF upload works
* [ ] File validation works
* [ ] Text extraction works
* [ ] Resume sections are identified
* [ ] Skills are extracted
* [ ] Education is extracted
* [ ] Projects are extracted
* [ ] Experience is extracted

## Job Matching

* [ ] Job description input works
* [ ] Skills are matched
* [ ] Missing skills are identified
* [ ] Match score is calculated
* [ ] ATS analysis is generated

## Security

* [ ] PII detection works
* [ ] URL extraction works
* [ ] Suspicious URL detection works
* [ ] Threat intelligence integration works
* [ ] Document security checks work
* [ ] Risk classification works
* [ ] Findings have explanations
* [ ] Recommendations are generated

## AI

* [ ] Groq integration works
* [ ] Qwen model integration works
* [ ] Structured output validation works
* [ ] Multiple API keys supported
* [ ] Round-robin key selection works
* [ ] Failed/rate-limited keys enter cooldown
* [ ] Retry limits exist
* [ ] API keys never reach frontend

## UI

* [ ] Desktop responsive
* [ ] Tablet responsive
* [ ] Mobile responsive
* [ ] Keyboard accessible
* [ ] Loading states implemented
* [ ] Error states implemented
* [ ] Empty states implemented
* [ ] No horizontal overflow
* [ ] No unnecessary animations
* [ ] No excessive gradients
* [ ] No decorative AI-slop UI

---

# 83. Product Principle

The final product should feel like:

> **A serious security-aware resume analysis tool.**

Not:

> **An AI demo with a resume upload button.**

Every visual element should answer one of three questions:

```text
Does this help the user understand their resume?
Does this help the user understand a security risk?
Does this help the user take action?
```

If the answer is no, remove it.
