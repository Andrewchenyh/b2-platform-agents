from mcp.server.fastmcp import FastMCP

mcp = FastMCP("b2-tools", host="127.0.0.1", port=8001)

@mcp.tool()
def match_volunteers(project_id: str) -> dict:
    """Return ranked volunteers for a project (synthetic data)."""
    if project_id != "P001":
        return {"error": "project_not_found"}
    return {
        "candidates": [
            {"name": "Alice", "score": 95, "skills": ["Python", "SQL"],
             "skill_status": "verified", "hours_per_week": 12},
            {"name": "Emma", "score": 80, "skills": ["Python", "SQL"],
             "skill_status": "self_reported", "hours_per_week": 10},
        ],
        "excluded": [{"name": "Carol", "reason": "6 hours available, 8 required"}],
    }

if __name__ == "__main__":
    mcp.run(transport="streamable-http")