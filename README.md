
```
search_agents_mcp/README.md
```

---

```markdown
# 📦 Claude MCP Search Agents Server (Python)

This project implements a **Model Context Protocol (MCP) server** in **Python**
that connects to **Claude Desktop / Cursor MCP** and exposes multiple **custom search tools**, including:

* 📚 Book Search (Title / ISBN – Google Books API)
* 🎬 Movie Search (Title – OMDb API)
* 💾 Local JSON persistence for caching results

Claude or Cursor can automatically invoke these tools using **MCP over stdio**.

---

## 📁 Project Structure

```

search_agents_mcp/
│
├── .venv/                     
│
├── data/                      
│   ├── books.json             
│   └── movies.json           
│
├── book_agent.py              
├── movie_agent.py             
├── server.py                  
├── requirements.txt           
├── .env                       
└── README.md

```

---

## ⚙️ Requirements

* Python **3.10+**
* Claude Desktop **or** Cursor IDE
* Internet connection
* Google Books API (no key required)
* OMDb API key (required)

---

## 🔑 API Keys

### 🎬 OMDb API (Required for movie search)

Create a free API key:
👉 https://www.omdbapi.com/apikey.aspx

Create a `.env` file in project root:

```

OMDB_API_KEY=your_real_omdb_api_key_here

## 📦 Install Dependencies

### 1️⃣ Create & activate virtual environment

```bash
python -m venv .venv
````

**Windows**

```bash
.venv\Scripts\activate
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

---

### 2️⃣ Install required packages

```bash
pip install -r requirements.txt
```

`requirements.txt`

```
mcp
requests
python-dotenv
```

---

## 🗂 Initialize Data Files (IMPORTANT)

Create the following files if they don’t exist:

```
data/books.json
data/movies.json
```

Content for both files:

```json
[]
```

This prevents JSON parsing errors at runtime.

---

## 🛠️ Tools Included

### 📚 Book Search Tool

* Search by **Book Title**
* Search by **ISBN-10 / ISBN-13**
* Uses **Google Books API**
* Stores results locally in `books.json`

**Tool name**

```
search_book
```

---

### 🎬 Movie Search Tool

* Search by **Movie Title**
* Uses **OMDb API**
* Stores results locally in `movies.json`

**Tool name**

```
search_movie
```

---

## 🚀 How to Run MCP Server (Local Test)

Before connecting to Claude or Cursor, **always test locally**.

```bash
cd D:/assignments/search_agents_mcp
python server.py
## 🔌 Claude Desktop MCP Configuration

### 📍 Config file location (Windows)

```
%APPDATA%\Claude\claude_desktop_config.json
```

---

### ✅ MCP Server Configuration (IMPORTANT: absolute paths)

```json
{
  "mcpServers": {
    "search-agents": {
      "command": "D:/assignments/search_agents_mcp/.venv/Scripts/python.exe",
      "args": ["D:/assignments/search_agents_mcp/server.py"]
    }
  }
}
```
---

### 🔁 Restart Claude Desktop



Author: **Husen Basha**




x
