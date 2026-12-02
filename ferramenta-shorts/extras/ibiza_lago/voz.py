# gera work/f*.mp3 + tempos por palavra (voz feminina neural) para cada fala da bonequinha
import asyncio, json, os, edge_tts
os.environ.setdefault("SSL_CERT_FILE", "/root/.ccr/ca-bundle.crt")
VOICE, RATE = "pt-BR-ThalitaMultilingualNeural", "+12%"
async def one(f):
    kw = dict(rate=RATE, proxy=os.environ.get("HTTPS_PROXY"))
    try: c = edge_tts.Communicate(f.get("tts", f["txt"]), VOICE, boundary="WordBoundary", **kw)
    except TypeError: c = edge_tts.Communicate(f.get("tts", f["txt"]), VOICE, **kw)
    words = []
    with open(f"work/{f['id']}.mp3", "wb") as out:
        async for ch in c.stream():
            if ch["type"] == "audio": out.write(ch["data"])
            elif ch["type"] == "WordBoundary": words.append({"w": ch["text"], "t": ch["offset"]/1e7, "d": ch["duration"]/1e7})
    return words
async def main():
    F = json.load(open("falas.json")); R = await asyncio.gather(*[one(f) for f in F])
    json.dump({f["id"]: r for f, r in zip(F, R)}, open("work/palavras.json", "w"), ensure_ascii=False)
    for f, r in zip(F, R): print(f["id"], len(r), round(r[-1]["t"] + r[-1]["d"], 2))
asyncio.run(main())
