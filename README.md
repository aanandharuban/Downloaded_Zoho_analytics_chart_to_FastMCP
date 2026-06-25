# 📊 Zoho Analytics MCP Visualizer

A lightweight **Model Context Protocol (MCP)** server built with **FastMCP** that securely renders **Zoho Analytics HTML exports** inside MCP-compatible AI clients. The server automatically embeds local image assets as **Base64** data URIs, allowing reports to be displayed seamlessly in environments where direct file system access is restricted.

---

## ✨ Features

* 🚀 Built with **FastMCP**
* 🔒 Secure rendering using the **Model Context Protocol (MCP)**
* 🖼️ Automatically embeds local images into HTML using Base64 encoding
* 📄 Supports static HTML reports exported from Zoho Analytics
* 🌐 Displays reports directly inside MCP-compatible clients
* ⚡ Lightweight and requires no external web server
* 🧩 Compatible with the **MCP Inspector** and other MCP-enabled applications

---

## 📖 Overview

Zoho Analytics exports reports as standalone HTML files. While these files work correctly in a browser, they typically reference charts and graphics using local image paths such as:

```html
<img src="Image_0_12906304904708444732.png">
```

Modern AI applications and sandboxed environments intentionally block direct access to local files for security reasons. As a result, these images fail to load when the HTML is rendered through an MCP client.

This project eliminates that limitation by converting all local image references into embedded Base64 data URIs before rendering.

### Rendering Workflow

```text
                Zoho Analytics Export
                        │
                        ▼
                 report.html
                        │
                        │ References local PNG files
                        ▼
                FastMCP Backend (server.py)
                        │
        ┌───────────────┴────────────────┐
        │                                │
        │ Read HTML                      │
        │ Locate <img> tags              │
        │ Convert PNG → Base64           │
        │ Replace image paths            │
        └───────────────┬────────────────┘
                        │
             JSON Resource Response
                        │
                        ▼
               viewer.html (Frontend)
                        │
        Uses MCP ext-apps SDK to render
                        │
                        ▼
          Interactive Report inside AI Client
```

---

## 🏗️ Architecture

### Backend (`server.py`)

The FastMCP server is responsible for:

* Reading the exported Zoho Analytics HTML report
* Detecting all local image references
* Encoding image files into Base64
* Injecting encoded images directly into the HTML
* Returning the processed HTML as an MCP resource

### Frontend (`viewer.html`)

The frontend is a lightweight HTML application that:

* Receives the processed HTML from the MCP server
* Uses the **@modelcontextprotocol/ext-apps** SDK
* Dynamically injects the HTML into the browser
* Displays the report exactly as it appears in Zoho Analytics

---

## 📁 Project Structure

```text
zoho-analytics-mcp-visualizer/
│
├── .venv/
│   └── ...                     # Python virtual environment
│
├── server.py                   # FastMCP backend
├── viewer.html                 # Frontend viewer
├── report.html                 # Zoho Analytics exported report
├── Image_0_12906304904708444732.png
├── Image_1_xxxxxxxxxxxxxxxxx.png
├── Image_2_xxxxxxxxxxxxxxxxx.png
│
├── README.md
└── requirements.txt
```

---

## ⚙️ How It Works

### Step 1 — Export a Report

Export any report or dashboard from **Zoho Analytics** as an HTML file.

Example:

```text
report.html
```

Along with the HTML, Zoho exports multiple image files:

```text
Image_0.png
Image_1.png
Image_2.png
...
```

---

### Step 2 — Process the Report

The FastMCP server:

1. Opens the HTML file
2. Finds every `<img>` element
3. Reads the referenced image
4. Converts the image into Base64
5. Replaces the image path with a Base64 data URI

Example transformation:

Before:

```html
<img src="Image_0.png">
```

After:

```html
<img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAA...">
```

The final HTML becomes completely self-contained.

---

### Step 3 — Return the HTML

The processed HTML is returned through an MCP Resource.

Example payload:

```json
{
  "html": "<html>...</html>"
}
```

---

### Step 4 — Render the Report

The frontend receives the HTML and injects it into the page using the MCP `ext-apps` SDK.

Because all images are embedded, the report renders perfectly without requiring access to the local filesystem.

---

## 🚀 Running the Project

### 1. Create a Virtual Environment

```bash
python -m venv .venv
```

### 2. Activate the Environment

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the MCP Server

```bash
python server.py
```

or

```bash
fastmcp dev server.py
```

---

## 📦 Requirements

* Python 3.10+
* FastMCP
* MCP SDK
* Modern web browser
* Zoho Analytics HTML export

---

## 🔒 Why Base64 Embedding?

AI applications and sandboxed environments cannot safely access arbitrary local files.

Instead of relying on:

```html
<img src="chart.png">
```

this project converts images into:

```html
<img src="data:image/png;base64,...">
```

This provides several benefits:

* ✅ No broken images
* ✅ No file permission issues
* ✅ Single self-contained HTML document
* ✅ Fully portable reports
* ✅ Secure rendering inside AI environments

---

## 🎯 Use Cases

* 📊 Visualizing Zoho Analytics reports inside AI assistants
* 🤖 MCP-powered data visualization tools
* 📈 Interactive dashboards in sandboxed environments
* 🧩 AI workflows requiring secure HTML rendering
* 🖥️ Local report visualization without external hosting

---

## 🛠️ Tech Stack

| Component     | Technology                   |
| ------------- | ---------------------------- |
| Backend       | Python                       |
| MCP Framework | FastMCP                      |
| Frontend      | HTML, JavaScript             |
| Communication | Model Context Protocol (MCP) |
| Rendering     | MCP ext-apps SDK             |
| Report Source | Zoho Analytics               |

---

## 📌 Limitations

* Supports **static HTML exports** generated by Zoho Analytics.
* JavaScript-based interactions from the original export may not function if they rely on external resources.
* Images must exist alongside the exported HTML before processing.

---

## 🔮 Future Enhancements

* 📊 Support for complete dashboard exports
* 🔄 Automatic refresh of updated reports
* 📁 Multiple report management
* 🌙 Dark mode support
* 📤 Export rendered reports as PDF
* 📡 Live integration with the Zoho Analytics MCP Server
* 📈 Interactive chart enhancements

---

## 🤝 Contributing

Contributions, feature requests, and bug reports are welcome. Feel free to fork the repository, submit pull requests, or open issues to help improve the project.

---

## 📄 License

This is open sourced project.

## ⭐ Acknowledgements

* **Zoho Analytics** for report exports
* **FastMCP** for the MCP server framework
* **Model Context Protocol (MCP)** for standardized AI tool integration
* **MCP ext-apps SDK** for secure frontend rendering
