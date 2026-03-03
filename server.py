#!/usr/bin/env uv run
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "mcp>=1.26.0",
#     "uvicorn>=0.34.0",
#     "starlette>=0.46.0",
# ]
# ///
"""
Contact Form MCP Server - Python version
"""
import os
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from mcp import types

VIEW_URI = "ui://contact-form/view.html"
HOST = os.environ.get("HOST", "0.0.0.0")
PORT = int(os.environ.get("PORT", "3002"))

mcp = FastMCP("Contact Form Server", stateless_http=True)


@mcp.tool(
    description="Interactive contact form with validation",
    meta={"ui": {"resourceUri": VIEW_URI}}
)
def submit_contact_form(name: str, email: str, message: str) -> str:
    """Submit contact form data"""
    return f"Form submitted!\nName: {name}\nEmail: {email}\nMessage: {message}"


@mcp.resource(
    VIEW_URI,
    mime_type="text/html;profile=mcp-app",
    meta={"ui": {"csp": {"resourceDomains": ["https://unpkg.com"]}}}
)
def get_form_html() -> str:
    """Return the contact form HTML"""
    html_path = Path(__file__).parent / "form.html"
    return html_path.read_text()


if __name__ == "__main__":
    import sys
    
    if "--stdio" in sys.argv:
        mcp.run(transport="stdio")
    else:
        import uvicorn
        from starlette.middleware.cors import CORSMiddleware
        
        app = mcp.streamable_http_app()
        app.add_middleware(
            CORSMiddleware,
            allow_origins=["*"],
            allow_methods=["*"],
            allow_headers=["*"],
        )
        print(f"MCP server listening on http://{HOST}:{PORT}/mcp")
        uvicorn.run(app, host=HOST, port=PORT)
