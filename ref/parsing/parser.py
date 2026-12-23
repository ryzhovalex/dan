import requests
import quopri
from bs4 import BeautifulSoup

# base_url = "https://guide.handmadehero.org"

with open("guide.html", "r") as f:
    raw = f.read()

html = quopri.decodestring(raw).decode("utf-8", errors="replace")
soup = BeautifulSoup(html, "html.parser")

with open("data.txt", "w+", encoding="utf-8") as f:
    for title_div in soup.find_all("div", class_="cineraProjectTitle"):
        title = title_div.get_text(strip=True)
        entries_div = title_div.find_next_sibling("div", class_="cineraIndexEntries")
        if entries_div is None:
            continue
    
        for a in entries_div.find_all("a"):
            href = a.get("href", "")
            text = a.get_text(strip=True)
            # print(f"[{title}] '{text}' -> '{href}'")
            print(f"Request '{href}' for content...")
            r = requests.get(href)
            r.raise_for_status()
            raw = r.content
            if b"=3D" in raw or b"=0D" in raw:
                html = quopri.decodestring(raw).decode("utf-8", errors="replace")
            else:
                html = r.text
            soup = BeautifulSoup(html, "html.parser")
            div = soup.find("div", class_="video_container")
            if div:
                video_id = div.get("data-videoid")
                title = title.strip()
                text = text.strip()
                video_id = video_id.strip()
                f.write(f"{title} | {text} | {video_id}\n")
            else:
                assert False, "no video container"
