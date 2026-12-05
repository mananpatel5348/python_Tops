url = "https://www.gmail.com"

if url.startswith("https://") or url.startswith("http://"):
    if url.endswith(".com") or url.endswith(".in"):
        print("valid url")
    else:
        print("invalid url")
else:
    print("invalid url")