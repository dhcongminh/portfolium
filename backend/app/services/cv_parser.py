"""Extract structured portfolio data from an uploaded CV (PDF/DOCX).

Strategy: extract raw text, then try the configured AI endpoint for a
high-quality structured parse; fall back to a heuristic parser so the
feature still works without any AI credentials.
"""

import io
import json
import re

from . import ai

SECTION_ALIASES = {
    "experience": ["experience", "work experience", "employment", "kinh nghiệm", "kinh nghiem"],
    "education": ["education", "học vấn", "hoc van", "academic"],
    "skills": ["skills", "technical skills", "kỹ năng", "ky nang", "technologies"],
    "projects": ["projects", "personal projects", "dự án", "du an"],
    "about": ["summary", "about", "objective", "profile", "giới thiệu", "gioi thieu"],
}

EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE_RE = re.compile(r"(?:\+?\d[\d\s().-]{7,}\d)")
URL_RE = re.compile(r"https?://[^\s|,;)\]]+")

KNOWN_SKILLS = [
    "Python", "JavaScript", "TypeScript", "Java", "C++", "C#", "Go", "Rust", "PHP",
    "Ruby", "Swift", "Kotlin", "SQL", "HTML", "CSS", "React", "Vue", "Angular",
    "Next.js", "Nuxt", "Node.js", "Express", "NestJS", "Django", "Flask", "FastAPI",
    "Spring", "Laravel", "Rails", "PostgreSQL", "MySQL", "MongoDB", "Redis",
    "Docker", "Kubernetes", "AWS", "GCP", "Azure", "Git", "CI/CD", "Linux",
    "GraphQL", "REST", "Tailwind", "Figma", "Photoshop", "Illustrator",
    "TensorFlow", "PyTorch", "Machine Learning",
]


def extract_text(filename: str, content: bytes) -> str:
    name = filename.lower()
    if name.endswith(".pdf"):
        from pypdf import PdfReader

        reader = PdfReader(io.BytesIO(content))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if name.endswith(".docx"):
        import docx

        document = docx.Document(io.BytesIO(content))
        return "\n".join(p.text for p in document.paragraphs)
    raise ValueError("Unsupported file type. Please upload a PDF or DOCX file.")


def parse_cv(text: str) -> dict:
    parsed = _parse_with_ai(text)
    if parsed is not None:
        return parsed
    return _parse_heuristic(text)


def _parse_with_ai(text: str) -> dict | None:
    prompt = (
        "Extract structured portfolio data from this CV/resume text. "
        "Respond with ONLY a JSON object (no markdown) with keys: "
        "hero {name, headline, tagline, location}, about (string, 2-3 sentence "
        "professional summary written in first person), skills (array of strings), "
        "experience (array of {company, role, start, end, description}), "
        "education (array of {school, degree, start, end, description}), "
        "projects (array of {name, description, url, tech: array of strings}), "
        "socials {github, linkedin, website, email, phone}. "
        "Use empty strings/arrays for missing data. Keep the CV's original language.\n\n"
        f"CV TEXT:\n{text[:12000]}"
    )
    raw = ai.complete(prompt)
    if not raw:
        return None
    try:
        raw = raw.strip()
        if raw.startswith("```"):
            raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw)
        data = json.loads(raw)
    except (json.JSONDecodeError, ValueError):
        return None
    if not isinstance(data, dict) or "hero" not in data:
        return None
    return data


def _parse_heuristic(text: str) -> dict:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    full_text = "\n".join(lines)

    email = EMAIL_RE.search(full_text)
    phone = PHONE_RE.search(full_text)
    urls = URL_RE.findall(full_text)
    github = next((u for u in urls if "github.com" in u), "")
    linkedin = next((u for u in urls if "linkedin.com" in u), "")
    website = next((u for u in urls if u not in (github, linkedin)), "")

    name = lines[0] if lines else ""
    headline = lines[1] if len(lines) > 1 and len(lines[1]) < 80 else ""

    sections = _split_sections(lines)
    skills = _extract_skills(sections.get("skills", []), full_text)

    return {
        "hero": {"name": name[:120], "headline": headline[:120], "tagline": "", "location": ""},
        "about": " ".join(sections.get("about", []))[:1000],
        "skills": skills,
        "experience": _extract_blocks(sections.get("experience", []), "company", "role"),
        "education": _extract_blocks(sections.get("education", []), "school", "degree"),
        "projects": [
            {"name": b["company"], "description": b["description"], "url": "", "tech": []}
            for b in _extract_blocks(sections.get("projects", []), "company", "role")
        ],
        "socials": {
            "github": github,
            "linkedin": linkedin,
            "website": website,
            "email": email.group(0) if email else "",
            "phone": phone.group(0).strip() if phone else "",
        },
    }


def _split_sections(lines: list[str]) -> dict[str, list[str]]:
    sections: dict[str, list[str]] = {}
    current = None
    for line in lines:
        lowered = line.lower().strip(" :.-—")
        matched = None
        if len(lowered) < 40:
            for key, aliases in SECTION_ALIASES.items():
                if any(lowered == a or lowered.startswith(a) for a in aliases):
                    matched = key
                    break
        if matched:
            current = matched
            sections.setdefault(current, [])
        elif current:
            sections[current].append(line)
    return sections


def _extract_skills(section_lines: list[str], full_text: str) -> list[str]:
    skills: list[str] = []
    for line in section_lines:
        for part in re.split(r"[,;•|·]", line):
            part = part.strip(" -•\t")
            if 1 < len(part) <= 30:
                skills.append(part)
    if not skills:
        lowered = full_text.lower()
        skills = [s for s in KNOWN_SKILLS if s.lower() in lowered]
    seen = set()
    unique = []
    for s in skills:
        if s.lower() not in seen:
            seen.add(s.lower())
            unique.append(s)
    return unique[:30]


def _extract_blocks(section_lines: list[str], primary: str, secondary: str) -> list[dict]:
    """Group section lines into entries; a line with a year range starts a new entry."""
    date_re = re.compile(r"(19|20)\d{2}\s*[-–—→to]+\s*((19|20)\d{2}|present|now|hiện tại)", re.I)
    blocks: list[dict] = []
    current: dict | None = None
    for line in section_lines:
        dates = date_re.search(line)
        if dates or (current is None and len(line) < 90):
            if current:
                blocks.append(current)
            title = date_re.sub("", line).strip(" -–|,")
            start, end = "", ""
            if dates:
                span = re.split(r"[-–—→]|to", dates.group(0), maxsplit=1, flags=re.I)
                start = span[0].strip()
                end = span[1].strip() if len(span) > 1 else ""
            current = {primary: title[:120], secondary: "", "start": start, "end": end, "description": ""}
        elif current is not None:
            if not current[secondary] and len(line) < 90:
                current[secondary] = line[:120]
            else:
                current["description"] = (current["description"] + " " + line).strip()[:800]
    if current:
        blocks.append(current)
    return blocks[:10]
