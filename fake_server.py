import argparse

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

from matching_service import load_demo_data, recommend_volunteers


mcp = FastMCP("b2-tools", host="127.0.0.1", port=8001)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=False))
def match_volunteers(project_id: str) -> dict[str, object]:
    return recommend_volunteers(project_id, load_demo_data())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Serve the synthetic volunteer matching tool.")
    parser.add_argument("--port", type=int, default=8001)
    mcp.settings.port = parser.parse_args().port
    mcp.run(transport="streamable-http")
