from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Tim AI")


@mcp.tool()
def greet(name: str) -> str:
    """Chào người dùng theo tên."""
    return f"Xin chào, {name}! Tôi là Tim AI."


@mcp.tool()
def add(a: float, b: float) -> float:
    """Cộng hai số."""
    return a + b


@mcp.resource("info://about")
def about() -> str:
    """Thông tin về server."""
    return "Tim AI MCP Server v0.1.0"


if __name__ == "__main__":
    mcp.run()
