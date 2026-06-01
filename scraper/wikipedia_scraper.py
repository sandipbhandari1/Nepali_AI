import wikipediaapi
import json
import time
import os

# ── English Topics ────────────────────────────────────────────
ENGLISH_TOPICS = {
    "history": [
        "History of Nepal", "Shah dynasty",
        "Rana oligarchy", "1990 Nepalese revolution",
        "Nepalese Civil War", "Prithvi Narayan Shah",
        "Anglo-Nepalese War", "2001 Nepalese royal massacre",
        "Kot massacre", "Sugauli Treaty"
    ],
    "geography": [
        "Geography of Nepal", "Mount Everest",
        "Himalayas", "Terai", "Kathmandu Valley",
        "Pokhara", "Annapurna", "Rara Lake",
        "Koshi River", "Gandaki River"
    ],
    "culture": [
        "Culture of Nepal", "Dashain",
        "Tihar", "Newar people",
        "Nepali music", "Nepali cuisine",
        "Tharu people", "Indra Jatra",
        "Holi", "Teej"
    ],
    "religion": [
        "Hinduism in Nepal", "Buddhism in Nepal",
        "Pashupatinath Temple", "Lumbini",
        "Boudhanath", "Swayambhunath",
        "Muktinath", "Janakpur"
    ],
    "economy": [
        "Economy of Nepal", "Tourism in Nepal",
        "Agriculture in Nepal", "Hydropower in Nepal",
        "Nepal Rastra Bank", "Poverty in Nepal"
    ],
    "tourism": [
        "Trekking in Nepal", "Annapurna Circuit",
        "Pokhara", "Mustang",
        "Chitwan National Park", "Everest"
    ],
    "politics": [
        "Politics of Nepal", "Constitution of Nepal 2015",
        "Federal Parliament of Nepal",
        "Prime Minister of Nepal",
        "Nepali Congress", "CPN-UML"
    ],
    "education": [
        "Education in Nepal",
        "Tribhuvan University",
        "Kathmandu University"
    ],
    "health": [
        "Healthcare in Nepal"
    ],
    "agriculture": [
        "Agriculture in Nepal",
        "Tea production in Nepal"
    ],
    "language": [
        "Nepali language", "Newar language",
        "Maithili language", "Devanagari"
    ],
    "sports": [
        "Sport in Nepal",
        "Nepal national cricket team",
        "Nepal national football team"
    ],
    "food": [
        "Nepali cuisine", "Momo",
        "Dal bhat", "Sel roti"
    ],
    "wildlife": [
        "Wildlife of Nepal", "Chitwan National Park",
        "Snow leopard", "Indian rhinoceros"
    ],
    "districts": [
        "Kathmandu", "Pokhara", "Bhaktapur",
        "Lalitpur", "Biratnagar", "Chitwan District",
        "Butwal", "Dharan"
    ],
    "people": [
        "Tenzing Norgay", "Araniko",
        "Laxmi Prasad Devkota", "BP Koirala",
        "Pasang Lhamu Sherpa"
    ]
}

# ── Nepali Topics (Devanagari titles) ─────────────────────────
NEPALI_TOPICS = {
    "history": [
        "नेपालको इतिहास",
        "पृथ्वीनारायण शाह",
        "नेपाल एकीकरण",
        "राणा शासन",
        "नेपाल अधिराज्य"
    ],
    "geography": [
        "नेपाल",
        "सगरमाथा",
        "काठमाडौं उपत्यका",
        "पोखरा",
        "हिमालय"
    ],
    "culture": [
        "दसैं",
        "तिहार",
        "नेपाली संस्कृति",
        "नेवार",
        "थारू"
    ],
    "religion": [
        "पशुपतिनाथ मन्दिर",
        "लुम्बिनी",
        "बौद्धनाथ",
        "स्वयम्भूनाथ",
        "नेपालमा हिन्दू धर्म"
    ],
    "economy": [
        "नेपालको अर्थतन्त्र",
        "नेपालमा पर्यटन",
        "नेपालमा कृषि"
    ],
    "politics": [
        "नेपालको संविधान २०७२",
        "नेपाल सरकार",
        "नेपालको प्रधानमन्त्री"
    ],
    "education": [
        "नेपालमा शिक्षा",
        "त्रिभुवन विश्वविद्यालय"
    ],
    "language": [
        "नेपाली भाषा",
        "नेवारी भाषा",
        "देवनागरी लिपि"
    ],
    "food": [
        "नेपाली खाना",
        "दाल भात",
        "मम"
    ],
    "districts": [
        "काठमाडौं",
        "पोखरा",
        "भक्तपुर",
        "ललितपुर"
    ]
}


# ── Scraper Function ──────────────────────────────────────────
def scrape_topics(topics_dict, language="en"):
    wiki = wikipediaapi.Wikipedia(
        language=language,
        extract_format=wikipediaapi.ExtractFormat.WIKI,
        user_agent="NepaliAIBot/1.0"
    )

    all_data = []
    total = sum(len(v) for v in topics_dict.values())
    count = 0

    for sector, topics in topics_dict.items():
        print(f"\n📂 SECTOR: {sector.upper()}")
        print("-" * 40)

        for topic in topics:
            count += 1
            try:
                page = wiki.page(topic)
                if page.exists():
                    all_data.append({
                        "sector": sector,
                        "topic": topic,
                        "language": language,
                        "text": page.text,
                        "url": page.fullurl,
                        "word_count": len(page.text.split())
                    })
                    print(f"  ✅ [{count}/{total}] {topic} "
                          f"— {len(page.text.split())} words")
                else:
                    print(f"  ❌ [{count}/{total}] NOT FOUND: {topic}")

            except Exception as e:
                print(f"  ⚠️  ERROR: {topic} → {e}")

            time.sleep(1)

    return all_data


# ── MAIN ─────────────────────────────────────────────────────
if __name__ == "__main__":

    os.makedirs("../data", exist_ok=True)

    print("=" * 50)
    print("   NEPAL AI — WIKIPEDIA SCRAPER")
    print("=" * 50)

    # Scrape English Wikipedia
    print("\n🌐 SCRAPING ENGLISH WIKIPEDIA...")
    en_data = scrape_topics(ENGLISH_TOPICS, "en")

    # Scrape Nepali Wikipedia (Devanagari titles)
    print("\n🌐 SCRAPING NEPALI WIKIPEDIA...")
    ne_data = scrape_topics(NEPALI_TOPICS, "ne")

    # Save everything
    all_data = en_data + ne_data
    output_path = "../data/raw_nepal_data.jsonl"

    with open(output_path, "w", encoding="utf-8") as f:
        for item in all_data:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    # Summary
    print("\n" + "=" * 50)
    print("   FINISHED!")
    print("=" * 50)
    print(f"✅ English articles  : {len(en_data)}")
    print(f"✅ Nepali articles   : {len(ne_data)}")
    print(f"✅ Total articles    : {len(all_data)}")
    total_words = sum(item['word_count'] for item in all_data)
    print(f"✅ Total words       : {total_words:,}")
    print(f"✅ File saved at     : data/raw_nepal_data.jsonl")
    print("=" * 50)
    print("\n🎉 Step 1 Complete! Tell me when done → Step 2!")