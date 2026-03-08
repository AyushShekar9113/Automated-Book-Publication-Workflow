# 📚 Automated Book Publication Workflow

An AI-powered pipeline for scraping, processing, and storing book chapters with semantic search capabilities.

## 🚀 Features

- **Web Scraping**: Extract chapter content from Wikisource using BeautifulSoup or Playwright
- **AI Writing**: Automated text enhancement (simulated AI writer)
- **AI Reviewing**: Text polishing for grammar and clarity (simulated AI reviewer)
- **Vector Storage**: Store processed chapters in ChromaDB vector database
- **Semantic Search**: Natural language queries to find relevant chapters
- **Dual Interfaces**: 
  - Web UI (Streamlit)
  - Command Line Interface (CLI)

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Streamlit | Web UI framework |
| BeautifulSoup | Web scraping |
| Playwright | Browser automation & screenshots |
| SentenceTransformer | Text embeddings (all-MiniLM-L6-v2) |
| ChromaDB | Vector database for semantic storage |
| requests | HTTP requests |

## 📁 Project Structure

```
assign/
├── main.py          # Streamlit web application
├── main1.py         # CLI version of the pipeline
├── cs.py            # Utility script for CSV generation
├── requirements.txt # Python dependencies
├── tips_data.csv    # Sample dataset (demo data)
├── output/          # Output directory
│   ├── chapter.txt  # Scraped chapter text
│   └── screenshot.png
└── README.md        # This file
```

## ⚡ Installation

