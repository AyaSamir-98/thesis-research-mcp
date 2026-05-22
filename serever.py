import asyncio
import json
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp import types
from dotenv import load_dotenv

from tools.search import search_papers, get_citations
from tools.library import save_paper, get_my_papers
from tools.summarize import summarize_paper
from tools.gaps import find_gaps

load_dotenv()
app = Server("thesis-mcp")

@app.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="search_papers",
            description="Search academic papers on Semantic Scholar by keyword. Use for finding papers related to thesis topics.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search keywords"},
                    "year_start": {"type": "integer", "description": "Earliest year (default 2018)"},
                    "limit": {"type": "integer", "description": "Number of results (default 10)"}
                },
                "required": ["query"]
            }
        ),
        types.Tool(
            name="get_citations",
            description="Get citation graph for a paper — what it references and what cites it.",
            inputSchema={
                "type": "object",
                "properties": {
                    "paper_id": {"type": "string", "description": "Semantic Scholar paper ID"},
                    "direction": {"type": "string", "enum": ["citations", "references", "both"]}
                },
                "required": ["paper_id"]
            }
        ),
        types.Tool(
            name="save_paper",
            description="Save a paper to your personal thesis library with chapter tag and notes.",
            inputSchema={
                "type": "object",
                "properties": {
                    "paper_id": {"type": "string"},
                    "title": {"type": "string"},
                    "authors": {"type": "string"},
                    "year": {"type": "integer"},
                    "abstract": {"type": "string"},
                    "url": {"type": "string"},
                    "chapter": {"type": "string", "description": "Which thesis chapter this belongs to"},
                    "notes": {"type": "string", "description": "Your personal notes on this paper"}
                },
                "required": ["paper_id", "title", "authors", "year", "abstract", "url", "chapter"]
            }
        ),
        types.Tool(
            name="get_my_papers",
            description="Retrieve papers from your thesis library, optionally filtered by chapter or status.",
            inputSchema={
                "type": "object",
                "properties": {
                    "chapter": {"type": "string", "description": "Filter by chapter name"},
                    "status": {"type": "string", "description": "Filter by status: to_read, reading, done"}
                }
            }
        ),
        types.Tool(
            name="summarize_paper",
            description="Get full details and thesis-relevant summary for a specific paper by ID.",
            inputSchema={
                "type": "object",
                "properties": {
                    "paper_id": {"type": "string", "description": "Semantic Scholar, DOI, or ArXiv ID"}
                },
                "required": ["paper_id"]
            }
        ),
        types.Tool(
            name="find_gaps",
            description="Return all saved papers so Claude can identify research gaps and novelty angles.",
            inputSchema={
                "type": "object",
                "properties": {
                    "chapter": {"type": "string", "description": "Optional: focus on one chapter"}
                }
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    if name == "search_papers":
        result = search_papers(**arguments)
    elif name == "get_citations":
        result = get_citations(**arguments)
    elif name == "save_paper":
        result = save_paper(**arguments)
    elif name == "get_my_papers":
        result = get_my_papers(**arguments)
    elif name == "summarize_paper":
        result = summarize_paper(**arguments)
    elif name == "find_gaps":
        result = find_gaps(**arguments)
    else:
        result = {"error": f"Unknown tool: {name}"}

    return [types.TextContent(type="text", text=json.dumps(result, indent=2))]

async def run():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

def main():
    asyncio.run(run())

if __name__ == "__main__":
    main()