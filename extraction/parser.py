from bs4 import BeautifulSoup
import re


def extract_fields(html, url):
    soup = BeautifulSoup(html, "html.parser")

    # Title
    title_tag = soup.find("h2") or soup.find("h1")
    title = title_tag.get_text(strip=True) if title_tag else "N/A"

    description = ""
#   Try multiple section names
    section_keywords = ["description", "overview", "purpose"]

    for keyword in section_keywords:
        header = soup.find(lambda tag: tag.name in ["h2", "h3"] and keyword in tag.text.lower())
        
        if header:
            content = []
            for sibling in header.find_next_siblings():
                if sibling.name in ["h2", "h3"]:
                    break
                content.append(sibling.get_text(" ", strip=True))
            
            description = " ".join(content)
            if description:
                break

# fallback (if nothing found) :)
    if not description:
        paragraphs = soup.find_all("p")
        description = " ".join([p.get_text() for p in paragraphs[:5]])

    return {
        "foa_id": generate_id(title),
        "title": title,
        "agency": "NIH",
        "open_date": "N/A",
        "close_date": "N/A",
        "eligibility": "Not extracted",
        "description": description[:1200] if description else "N/A",
        "award_range": "Not extracted",
        "source_url": url
    }    
def extract_date(text, keyword):
    pattern = r"\b\d{4}\b"
    matches = re.findall(pattern, text)
    return matches[0] if matches else "N/A"

def generate_id(title):
    return str(abs(hash(title)))[:8]




