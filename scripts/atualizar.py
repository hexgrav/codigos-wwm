#!/usr/bin/env python3
"""Busca a lista atual de códigos em codes.yar.gg e regrava codigos.json.
Roda no GitHub Actions (agendado) — assim o botão ATUALIZAR da página lê
sempre a lista mais nova do próprio repositório, sem CORS e sem baixar zip."""
import json, re, sys, urllib.request, datetime, pathlib

URL = "https://codes.yar.gg/"
req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
html = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "ignore")
codes = [c for c in re.findall(r'data-code="([^"]+)"', html) if c != "${escaped}"]
codes = list(dict.fromkeys(codes))
if len(codes) < 50:
    sys.exit(f"lista suspeita ({len(codes)} códigos) — não gravo nada")
out = {
    "atualizado_em": datetime.date.today().isoformat(),
    "fonte": URL,
    "total": len(codes),
    "codigos": codes,
}
pathlib.Path("codigos.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(f"OK: {len(codes)} códigos")
