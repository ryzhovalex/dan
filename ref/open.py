import webbrowser

base_url = "https://youtu.be/"

with open("data.txt", "r") as f:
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
