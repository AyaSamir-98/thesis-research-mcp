from semanticscholar import SemanticScholar
import os, json
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()
sch = SemanticScholar(api_key=os.getenv("S2_API_KEY"))

THESIS_CONTEXT = json.loads(
    (Path(__file__).parent.parent / "data" / "thesis.json").read_text()
)

def summarize_paper(paper_id: str) -> dict:
    paper = sch.get_paper(
        paper_id,
        fields=["title", "authors", "year", "abstract", "tldr",
                "openAccessPdf", "fieldsOfStudy", "citationCount"]
    )
    return {
        "title": paper.title,
        "year": paper.year,
        "authors": [a.name for a in paper.authors],
        "abstract": paper.abstract,
        "tldr": paper.tldr.get("text") if paper.tldr else None,
        "citation_count": paper.citationCount,
        "pdf_url": paper.openAccessPdf.get("url") if paper.openAccessPdf else None,
        "thesis_keywords_matched": [
            kw for kw in THESIS_CONTEXT["keywords"]
            if paper.abstract and kw.lower() in paper.abstract.lower()
        ],
        "note": "Use the abstract + tldr above to assess relevance to your thesis chapters: "
                + ", ".join(THESIS_CONTEXT["chapters"])
    }