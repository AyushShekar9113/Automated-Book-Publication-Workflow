import os
import uuid
import time
import streamlit as st
from bs4 import BeautifulSoup
# from playwright.sync_api import sync_playwright
from sentence_transformers import SentenceTransformer
import chromadb

# Initialize embedding model and ChromaDB
embedder = SentenceTransformer("all-MiniLM-L6-v2")
chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection("book_versions")

import requests
from bs4 import BeautifulSoup

# Scrape the chapter content from the URL using requests + BeautifulSoup
def scrape_chapter(url, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)

    # Placeholder for screenshot
    safe_id = str(uuid.uuid4())[:8]
    screenshot_path = os.path.join(output_dir, f"placeholder_{safe_id}.png")

    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            return f"❌ Failed to fetch URL. Status code: {response.status_code}", screenshot_path

        soup = BeautifulSoup(response.text, "html.parser")
        content_div = soup.find("div", {"class": "mw-parser-output"})
        if not content_div:
            return "❌ Could not find main content on the page.", screenshot_path

        text = content_div.get_text(separator="\n").strip()
        if not text:
            return "❌ Page content is empty after extraction.", screenshot_path

        return text, screenshot_path

    except Exception as e:
        return f"❌ Scraping failed: {str(e)}", screenshot_path

# Simulated AI writer
def ai_writer_spin(text):
    return f"✨[Spun Version]:\n{text[:300]}... [Spun and Enhanced]"

# Simulated AI reviewer
def ai_reviewer_refine(text):
    return f"✅[Reviewed Version]:\n{text[:300]}... [Polished]"

# Save final version to ChromaDB
def save_to_chromadb(text, version_id=None):
    embedding = embedder.encode(text).tolist()
    version_id = version_id or str(uuid.uuid4())
    collection.add(documents=[text], embeddings=[embedding], ids=[version_id])
    return version_id

# Search existing chapters
def search_chapter(query):
    embedding = embedder.encode(query).tolist()
    results = collection.query(query_embeddings=[embedding], n_results=1)
    return results['documents'][0][0] if results['documents'] else "No results found."

# Streamlit UI
st.set_page_config(page_title="📚 Book AI Pipeline", layout="centered")
st.title("📚 Automated Book Publication Workflow")

tab1, tab2 = st.tabs(["Run Full Pipeline", "🔍 Search Chapter"])

with tab1:
    st.subheader("Step 1: Enter Chapter URL")
    url = st.text_input("Paste a Wikisource chapter URL:")

    if url and st.button("Run Pipeline"):
        with st.spinner("Scraping chapter..."):
            raw_text, screenshot_path = scrape_chapter(url)

        if raw_text.startswith("❌"):
            st.error(raw_text)
        else:
            st.success("Scraping Done ✅")
            if os.path.exists(screenshot_path):
                st.image(screenshot_path, caption="Chapter Screenshot")

            st.subheader("Step 2: AI Writer Output")
            spun_text = ai_writer_spin(raw_text)
            st.text_area("Spun Version", spun_text, height=200)

            st.subheader("Step 3: AI Reviewer Output")
            reviewed_text = ai_reviewer_refine(spun_text)
            final_text = st.text_area("Final Reviewed Text", reviewed_text, height=200)

            if st.button("✅ Save to ChromaDB"):
                version_id = f"v{int(time.time())}"
                save_to_chromadb(final_text, version_id)
                st.success(f"Saved successfully with version ID: {version_id}")

with tab2:
    st.subheader("Semantic Search from Stored Chapters")
    query = st.text_input("Enter your query:")
    if query and st.button("Search"):
        result = search_chapter(query)
        st.text_area("Best Matching Chapter:", result, height=200)

st.caption("Created by Ayush · Powered by AI 📖✨")
