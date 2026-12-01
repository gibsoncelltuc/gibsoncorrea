import asyncio, json, os, sys, edge_tts
rate = sys.argv[1] if len(sys.argv) > 1 else "+12%"
voice = sys.argv[2] if len(sys.argv) > 2 else "pt-BR-FranciscaNeural"
os.environ.setdefault("SSL_CERT_FILE", "/root/.ccr/ca-bundle.crt")
text = " ".join(l.strip() for l in open("roteiro.txt") if l.strip())
async def main():
    kw = dict(rate=rate, proxy=os.environ.get("HTTPS_PROXY"))
    try: c = edge_tts.Communicate(text, voice, boundary="WordBoundary", **kw)
    except TypeError: c = edge_tts.Communicate(text, voice, **kw)
    words = []
    with open("voz.mp3", "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio": f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"w": ch["text"], "t": ch["offset"]/1e7, "d": ch["duration"]/1e7})
    json.dump(words, open("palavras.json", "w"), ensure_ascii=False, indent=0)
    print(len(words), "palavras; fim", words[-1]["t"]+words[-1]["d"] if words else None)
asyncio.run(main())
