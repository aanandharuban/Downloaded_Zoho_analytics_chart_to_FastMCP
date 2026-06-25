import os
import json
import base64
import re
from pathlib import Path
from fastmcp import FastMCP
from fastmcp.apps import AppConfig, ResourceCSP

mcp = FastMCP("Zoho Dashboard Visualizer")

BASE_DIR = Path(__file__).parent.resolve()
VIEW_URI = "ui://zoho-dashboard/view.html"

def embed_images(html_content: str, base_dir: Path) -> str:
    """Finds local images and embeds them as Base64 data URIs."""
    pattern = r'<img[^>]+src=[\'"]([^\'"]+)[\'"][^>]*>'
    
    def replacer(match):
        img_src = match.group(1)
        if img_src.startswith(("http://", "https://", "data:")):
            return match.group(0)
            
        img_path = (base_dir / img_src).resolve()
        if not img_path.exists():
            return match.group(0)
            
        try:
            ext = img_path.suffix.lower()
            mime = "image/png" if ext == ".png" else "image/jpeg" if ext in [".jpg", ".jpeg"] else "image/gif"
            with open(img_path, "rb") as f:
                encoded = base64.b64encode(f.read()).decode("utf-8")
            return match.group(0).replace(img_src, f"data:{mime};base64,{encoded}")
        except Exception:
            return match.group(0)
            
    return re.sub(pattern, replacer, html_content)


# 1. Serve the UI Shell
@mcp.resource(
    VIEW_URI,
    app=AppConfig(
        csp=ResourceCSP(
            resource_domains=[
                "https://unpkg.com",
                "https://cdn.tailwindcss.com"
            ]
        )
    ),
)
def serve_dashboard_ui() -> str:
    """Reads and returns the frontend HTML shell."""
    html_filepath = BASE_DIR / "viewer.html"
    with open(html_filepath, "r", encoding="utf-8") as file:
        return file.read()


# 2. The Tool that triggers the UI
@mcp.tool(app=AppConfig(resource_uri=VIEW_URI))
def render_zoho_report(filename: str = "report.html") -> str:
    """
    Reads the static Zoho HTML dashboard, embeds the images, 
    and sends the HTML payload to the frontend UI.
    """
    html_path = BASE_DIR / os.path.basename(filename)
    
    if not html_path.exists():
        return json.dumps({"error": f"File not found: {html_path}"})

    try:
        html = html_path.read_text(encoding="utf-8", errors="ignore")
        html = embed_images(html, BASE_DIR)
        
        # We send it exactly like your Chart.js pattern: as a JSON string
        payload = {
            "html": html,
            "filename": os.path.basename(filename)
        }
        return json.dumps(payload)
        
    except Exception as e:
        return json.dumps({"error": str(e)})


if __name__ == "__main__":
    # You can test this using the MCP Inspector!
    mcp.run()