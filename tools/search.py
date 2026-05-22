from semanticscholar import SemanticScholar
import os
from dotenv import load_dotenv

load_dotenv()
sch = SemanticScholar(api_key=os.getenv("S2_API_KEY"))

def search_papers(query: str, year_start: int = 2018, limit: int = 10) -> list:
    results = sch.search_paper(
        query,
        year=f"{year_start}-",
        limit=limit,
        fields=["title", "authors", "year", "abstract", "externalIds", "openAccessPdf", "citationCount"]
    )
    output = []
    for p in results:
        output.append({
            "id": p.paperId,
            "title": p.title,
            "authors": [a.name for a in p.authors],
            "year": p.year,
            "abstract": p.abstract,
            "citations": p.citationCount,
            "pdf_url": p.openAccessPdf.get("url") if p.openAccessPdf else None
        })
    return output

def get_citations(paper_id: str, direction: str = "both") -> dict:
    paper = sch.get_paper(
        paper_id,
        fields=["title", "citations", "references",
                "citations.title", "citations.year", "citations.authors",
                "references.title", "references.year", "references.authors"]
    )
    result = {"paper": paper.title}
    if direction in ("citations", "both"):
        result["cited_by"] = [
            {"title": c.title, "year": c.year,
             "authors": [a.name for a in c.authors]}
            for c in (paper.citations or [])
        ]
    if direction in ("references", "both"):
        result["references"] = [
            {"title": r.title, "year": r.year,
             "authors": [a.name for a in r.authors]}
            for r in (paper.references or [])
        ]
    return result