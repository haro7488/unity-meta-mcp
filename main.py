from mcp.server.fastmcp import FastMCP

mcp = FastMCP("unity-meta-mcp")


@mcp.tool()
def ping() -> str:
    """Health check tool. Returns 'pong' if the server is alive."""
    return "pong"


if __name__ == "__main__":
    mcp.run()