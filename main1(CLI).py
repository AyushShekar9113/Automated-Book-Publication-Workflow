import os
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from sentence_transformers import SentenceTransformer
import chromadb
import uuid
import time

# Initialize embedding model and ChromaDB
embedder = SentenceTransformer("all-MiniLM-L6-v2")
chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection("book_versions")

def scrape_chapter(url, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        print(f"[+] Navigating to {url} ...")
        page.goto(url)
        page.screenshot(path=f"{output_dir}/screenshot.png", full_page=True)
        html = page.content()
        browser.close()

        soup = BeautifulSoup(html, "html.parser")
        content_div = soup.find("div", {"class": "mw-parser-output"})
        text = content_div.get_text(separator="\n") if content_div else "No content"
        with open(f"{output_dir}/chapter.txt", "w", encoding='utf-8') as f:
            f.write(text)
    print("[+] Chapter scraped and screenshot saved.")
    return text

def ai_writer_spin(text):
    print("[AI Writer] Spinning the chapter with literary enhancements...")
    # Replace with Gemini API call
    return f"✨[Spun Version]:\n{text[:300]}... [Spun and Enhanced]"

def ai_reviewer_refine(text):
    print("[AI Reviewer] Reviewing for grammar, clarity, and tone...")
    # Replace with Gemini API call
    return f"✅[Reviewed Version]:\n{text[:300]}... [Polished]"

def human_review(text):
    print("\n--- AI Output Preview ---\n")
    print(text[:500])
    choice = input("\nOptions - Accept (a), Edit (e), Reject (r): ").strip().lower()
    if choice == 'e':
        print("\nEnter your edited text (paste full content):")
        edited_text = input(">>> ")
        return edited_text
    elif choice == 'a':
        return text
    else:
        print("[-] Rejected. Aborting this iteration.")
        return None

def save_to_chromadb(text, version_id=None):
    embedding = embedder.encode(text).tolist()
    version_id = version_id or str(uuid.uuid4())
    collection.add(documents=[text], embeddings=[embedding], ids=[version_id])
    print(f"[+] Saved version {version_id} to ChromaDB.")

def search_chapter(query):
    embedding = embedder.encode(query).tolist()
    results = collection.query(query_embeddings=[embedding], n_results=1)
    if results and results['documents']:
        print("\n🔍 Best Matching Chapter:\n")
        print(results['documents'][0][:500], "\n...")
    else:
        print("No relevant chapters found.")

def pipeline(url):
    raw_text = scrape_chapter(url)
    spun_text = ai_writer_spin(raw_text)
    reviewed_text = ai_reviewer_refine(spun_text)
    final_text = human_review(reviewed_text)
    if final_text:
        version_id = f"v{int(time.time())}"
        save_to_chromadb(final_text, version_id)
    else:
        print("[-] Final version not saved.")

def main():
    while True:
        print("\n=== Automated Book Publication Workflow ===")
        print("1. Run Full Pipeline")
        print("2. Search Stored Chapters")
        print("3. Exit")
        choice = input("Select an option: ").strip()
        if choice == "1":
            url = input("Enter chapter URL: ").strip()
            pipeline(url)
        elif choice == "2":
            query = input("Enter your query: ").strip()
            search_chapter(query)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()