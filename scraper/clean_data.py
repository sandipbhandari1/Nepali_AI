import json
import re
import unicodedata
import os

def clean_text(text, language="en"):
    """Clean raw Wikipedia text"""
    
    # Normalize Unicode (very important for Nepali)
    text = unicodedata.normalize("NFC", text)
    
    # Remove URLs
    text = re.sub(r"http\S+|www\.\S+", "", text)
    
    # Remove HTML tags
    text = re.sub(r"<[^>]+>", "", text)
    
    # Remove Wikipedia reference markers like [1], [2]
    text = re.sub(r"\[\d+\]", "", text)
    
    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text).strip()
    
    # Nepali specific cleaning
    if language == "ne":
        # Fix repeated Devanagari punctuation
        text = re.sub(r"[।]{2,}", "।", text)
    
    return text


def chunk_text(text, chunk_size=300):
    """
    Split long articles into smaller chunks
    300 words per chunk is good for training
    """
    words = text.split()
    chunks = []
    
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        # Only keep chunks with enough content
        if len(chunk.split()) > 50:
            chunks.append(chunk)
    
    return chunks


def process_all_data():
    input_path  = "../data/raw_nepal_data.jsonl"
    output_path = "../data/clean_nepal_data.jsonl"
    
    if not os.path.exists(input_path):
        print("❌ ERROR: raw_nepal_data.jsonl not found!")
        print("   Make sure you ran wikipedia_scraper.py first")
        return
    
    print("=" * 50)
    print("   NEPAL AI — DATA CLEANER")
    print("=" * 50)
    
    all_chunks = []
    total_articles = 0
    skipped = 0
    
    with open(input_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            try:
                item = json.loads(line)
                total_articles += 1
                
                # Clean the text
                cleaned = clean_text(
                    item["text"], 
                    item.get("language", "en")
                )
                
                # Skip if too short after cleaning
                if len(cleaned.split()) < 50:
                    skipped += 1
                    continue
                
                # Split into chunks
                chunks = chunk_text(cleaned, chunk_size=300)
                
                for chunk in chunks:
                    all_chunks.append({
                        "sector"  : item["sector"],
                        "topic"   : item["topic"],
                        "language": item.get("language", "en"),
                        "text"    : chunk,
                        "url"     : item.get("url", "")
                    })
                    
            except Exception as e:
                print(f"⚠️  Error processing line: {e}")
                skipped += 1
    
    # Save cleaned chunks
    with open(output_path, "w", encoding="utf-8") as f:
        for chunk in all_chunks:
            f.write(json.dumps(chunk, ensure_ascii=False) + "\n")
    
    # Count by language
    en_chunks = [c for c in all_chunks if c["language"] == "en"]
    ne_chunks = [c for c in all_chunks if c["language"] == "ne"]
    
    # Count by sector
    sectors = {}
    for chunk in all_chunks:
        sector = chunk["sector"]
        sectors[sector] = sectors.get(sector, 0) + 1
    
    # Print summary
    print(f"\n📊 RESULTS")
    print("-" * 40)
    print(f"Total articles processed : {total_articles}")
    print(f"Skipped (too short)      : {skipped}")
    print(f"Total chunks created     : {len(all_chunks)}")
    print(f"English chunks           : {len(en_chunks)}")
    print(f"Nepali chunks            : {len(ne_chunks)}")
    
    print(f"\n📂 CHUNKS BY SECTOR")
    print("-" * 40)
    for sector, count in sorted(sectors.items()):
        bar = "█" * (count // 5)
        print(f"  {sector:<15} {count:>4} chunks  {bar}")
    
    print(f"\n✅ Saved to: data/clean_nepal_data.jsonl")
    print("=" * 50)
    print("\n🎉 Step 2 Complete! Tell me when done → Step 3!")


# ── Run ───────────────────────────────────────────────────────
if __name__ == "__main__":
    process_all_data()