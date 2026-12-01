# gera data.js: palavras com tempo, texto da legenda (maiusculo), grupo de legenda e destaque
import json, re
W = json.load(open("palavras.json"))
toks = " ".join(l.strip() for l in open("roteiro.txt") if l.strip()).split()
assert len(toks) == len(W), (len(toks), len(W))
KEY = {"custa","desliga","três","suando","conta","fácil","puxa","horas","preço","luz","inverter","gelado","quatrocentos","cinquenta","watts","oito","real","sessenta","café","mês","cento","dez","convencional","setenta","disparar","dezesseis","nunca","máximo","vinte","cinco","sujo","entupido","dobrado","aberta","inteira","vilão","manda","segue","perfil","noite","toda","reais"}
out, g, n, chars = [], 0, 0, 0
for i, (w, tk) in enumerate(zip(W, toks)):
    x = tk.upper()
    if n and (n >= 3 or chars + len(x) > 17): g += 1; n = 0; chars = 0
    base = re.sub(r"[^\wÀ-ú-]", "", tk.lower())
    out.append({"x": x, "t": round(w["t"], 3), "d": round(w["d"], 3), "g": g, "k": 1 if base in KEY else 0})
    n += 1; chars += len(x) + 1
    if re.search(r"[.?!:,]$", tk): g += 1; n = 0; chars = 0
json.dump({"v0": 0.12, "dur": 65.8334, "words": out}, open("data.tmp", "w"), ensure_ascii=False)
open("data.js", "w").write("const DATA=" + open("data.tmp").read() + ";\n")
import os; os.remove("data.tmp"); print("grupos:", g + 1)
