from .library import get_my_papers
import json

def find_gaps(chapter: str = None) -> dict:
    papers = get_my_papers(chapter=chapter)
    if not papers:
        return {"message": "No papers saved yet.", "papers": []}
    return {
        "total_papers": len(papers),
        "chapter_filter": chapter or "all",
        "papers": [
            {
                "title": p["title"],
                "year": p["year"],
                "chapter": p["chapter"],
                "notes": p["notes"]
            }
            for p in papers
        ],
        "instruction": "Analyze the above papers and identify: (1) what methods have NOT been applied to pharmaceutical supply chains, (2) what combinations of approaches are missing, (3) what your thesis can uniquely contribute."
    }