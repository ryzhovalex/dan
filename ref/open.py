import webbrowser
from pathlib import Path

base_url = "https://youtu.be/"

with open(Path(Path(__file__).parent, "links.txt"), "r") as f:
    for line in f.readlines():        
        if not line.strip():
            continue
        if line.startswith("*"):
            continue
        x,y,z = line.split("|")
        id = z.strip() 
        url = base_url + id
        webbrowser.open(url)
        break



