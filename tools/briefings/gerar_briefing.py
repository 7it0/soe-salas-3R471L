#!/usr/bin/env python3
"""Gera o briefing pré-reunião de uma Sala (layout azul) a partir de um JSON.

Uso:
  python3 tools/briefings/gerar_briefing.py tools/briefings/dados/<arquivo>.json

Saídas (na pasta indicada em "saida" no JSON, relativa à raiz do repositório):
  index.html  página do briefing (texto para o Teams com botão de copiar + esquema)
  esquema.svg esquema topológico isolado
  esquema.png esquema em PNG com fundo branco (requer google-chrome headless)
"""
import html
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CORES = [(50, "#e8833a"), (70, "#f2c14e"), (85, "#4fb3a9"), (999, "#1f6fb2")]
SEM_VU = "#c9cfdd"
TOPO = 40  # faixa do título no PNG
LEGENDA = [("#e8833a", "abaixo de 50%"), ("#f2c14e", "50 a 69%"),
           ("#4fb3a9", "70 a 84%"), ("#1f6fb2", "85% ou mais")]


def cor(v):
    if v is None:
        return SEM_VU
    for lim, c in CORES:
        if v < lim:
            return c


def fmt(v):
    return (f"{v:.1f}".replace(".", ",") if isinstance(v, float) and v % 1 else f"{int(v)}") + "%"


def esquema_svg(d, tema_fixo=False):
    """SVG do esquema. tema_fixo=True usa cores fixas (PNG com fundo branco)."""
    e = d["esquema"]
    ink = "#101523" if tema_fixo else "var(--ink)"
    mute = "#4a5268" if tema_fixo else "var(--mute)"
    line = "#9aa6c8" if tema_fixo else "var(--line)"
    bg = "#ffffff" if tema_fixo else "var(--bg)"
    w, h = e["largura"], e["altura"] + (TOPO if tema_fixo else 0)
    out = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" '
           f'aria-label="{html.escape(e["titulo"])}" font-family="Inter,system-ui,sans-serif">']
    if tema_fixo:
        out.append(f'<rect width="{w}" height="{h}" fill="#ffffff"/>')
        out.append(f'<text x="24" y="34" font-size="20" font-weight="600" fill="{ink}">{html.escape(e["titulo"])}</text>')
        out.append(f'<g transform="translate(0,{TOPO})">')
    out.append(f'<g stroke="{line}" stroke-width="4" fill="none">')
    for p in e["trechos"]:
        dash = ' stroke-dasharray="8 6"' if p.get("tracejado") else ""
        out.append(f'<path d="{p["d"]}"{dash}/>')
    out.append("</g>")
    for t in e.get("rotulos", []):
        out.append(f'<text x="{t["x"]}" y="{t["y"]}" font-size="{t.get("tam", 16)}" '
                   f'font-weight="{t.get("peso", 600)}" text-anchor="{t.get("ancora", "start")}" '
                   f'fill="{mute if t.get("suave") else ink}">{html.escape(t["texto"])}</text>')
    for n in e["nos"]:
        v = n.get("vu")
        x, y = n["x"], n["y"]
        r = 34 if v is not None else 13
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cor(v)}" stroke="{bg}" stroke-width="3"/>')
        if n.get("espera"):
            out.append(f'<circle cx="{x}" cy="{y}" r="{r + 7}" fill="none" stroke="#d62839" stroke-width="3" stroke-dasharray="6 4"/>')
        if v is not None:
            fill = "#ffffff" if v >= 85 else "#101523"
            out.append(f'<text x="{x}" y="{y + 6}" text-anchor="middle" font-size="18" font-weight="600" fill="{fill}">{fmt(v)}</text>')
        lado = n.get("rotulo", "abaixo")
        dx, dy, anc = {"abaixo": (0, r + 24, "middle"), "acima": (0, -r - 12, "middle"),
                       "direita": (r + 12, 6, "start"), "esquerda": (-r - 12, 6, "end")}[lado]
        out.append(f'<text x="{x + dx}" y="{y + dy}" text-anchor="{anc}" font-size="18" font-weight="600" fill="{ink}">{html.escape(n["nome"])}</text>')
        if n.get("detalhe"):
            out.append(f'<text x="{x + dx}" y="{y + dy + 20}" text-anchor="{anc}" font-size="15" fill="{mute}">{html.escape(n["detalhe"])}</text>')
    if tema_fixo:
        out.append("</g>")
        lx, ly = 24, h - 22
        for c, t in LEGENDA + [(SEM_VU, "fio d'água / sem VU")]:
            out.append(f'<circle cx="{lx + 8}" cy="{ly - 5}" r="8" fill="{c}"/>'
                       f'<text x="{lx + 22}" y="{ly}" font-size="14" fill="{mute}">{html.escape(t)}</text>')
            lx += 32 + 8 * len(t)
    out.append("</svg>")
    return "\n".join(out)


def pagina(d, svg):
    esc = html.escape
    leg = "".join(f'<span><i class="sw" style="background:{c}"></i>{esc(t)}</span>' for c, t in LEGENDA)
    leg += f'<span><i class="sw" style="background:{SEM_VU}"></i>fio d\'água ou sem volume útil informado</span>'
    if any(n.get("espera") for n in d["esquema"]["nos"]):
        leg += '<span><i class="sw" style="border:3px dashed #d62839"></i>acima do volume de espera</span>'
    aviso = (f'<p style="margin-top:12px;background:#fff;color:#101523;border-radius:8px;padding:10px 14px;opacity:1"><strong>Exemplo de formato.</strong> {esc(d["aviso"])}</p>' if d.get("aviso") else "")
    pontos = "".join(f"<li>{esc(p)}</li>" for p in d.get("pontos_principais", []))
    links = "".join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in d.get("links", []))
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(d["titulo_pagina"])}</title>
<meta name="claude:search" content="{esc(d["descricao"])}">
<meta name="description" content="{esc(d["descricao"])}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Space+Grotesk:wght@600&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#0a0d18);--ink:light-dark(#101523,#e9ecf7);--mute:light-dark(#4a5268,#a6aec4);--zone:light-dark(#eef2ff,#141a2e);--line:light-dark(#9aa6c8,#4b5578);--cob:#1240e0}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
header{{background:var(--cob);color:#fff;padding:22px 16px}}
header div,main,.wide{{max-width:1240px;margin:0 auto}}
h1{{font:600 clamp(26px,4vw,42px)/1.08 "Space Grotesk",Inter,sans-serif;margin:6px 0 8px}}
header p{{margin:0;opacity:.9}}
header a{{color:#fff}}
main{{padding:20px 16px 12px;display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:24px}}
@media(max-width:900px){{main{{grid-template-columns:minmax(0,1fr)}}}}
section{{background:var(--zone);border-radius:10px;padding:16px}}
.wide{{padding:0 16px 40px;display:grid;gap:24px}}
h2{{font:600 20px/1.2 "Space Grotesk",Inter,sans-serif;margin:0 0 10px}}
svg{{width:100%;height:auto;display:block}}
.leg{{display:flex;flex-wrap:wrap;gap:8px 16px;font-size:14px;margin-top:10px;color:var(--mute)}}
.leg span{{display:inline-flex;align-items:center;gap:6px}}
.sw{{width:16px;height:16px;border-radius:50%;display:inline-block}}
pre{{white-space:pre-wrap;font:15px/1.5 Inter,sans-serif;background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:14px;margin:0}}
button,.btn{{font:600 16px Inter,sans-serif;background:var(--cob);color:#fff;border:0;border-radius:8px;padding:0 18px;min-height:44px;cursor:pointer;margin:0 8px 12px 0;display:inline-flex;align-items:center;text-decoration:none}}
button:focus-visible,.btn:focus-visible{{outline:3px solid #ff9f1c;outline-offset:2px}}
.note{{font-size:14px;color:var(--mute);margin:10px 0 0}}
.como{{border-left:4px solid var(--cob);padding:8px 12px;background:var(--bg);border-radius:0 8px 8px 0;font-size:14px;margin-top:12px}}
ul{{margin:0;padding-left:20px}} li{{margin:4px 0}}
a{{color:light-dark(#1240e0,#8fa8ff)}}
footer{{font-size:13px;color:var(--mute);text-align:center;padding:0 16px 32px}}
</style></head><body>
<header><div><p>SOE/ANA · {esc(d.get("rotulo", "Briefing pré-reunião"))} · {esc(d["data_reuniao_extenso"])}</p>
<h1>{esc(d["titulo"])}</h1>
<p>{esc(d["subtitulo"])}</p>{aviso}</div></header>
<main>
<section aria-labelledby="t-esq"><h2 id="t-esq">{esc(d["esquema"]["titulo"])}</h2>
{svg}
<div class="leg">{leg}</div>
<div class="como"><strong>Como ler.</strong> {esc(d["como_ler"])}</div>
<p class="note">{esc(d["fonte_esquema"])}</p>
<p><a class="btn" href="esquema.png" download>Baixar esquema · PNG</a></p>
</section>
<section aria-labelledby="t-txt"><h2 id="t-txt">Texto para o Teams</h2>
<button id="cp" type="button">Copiar texto</button>
<pre id="txt">{esc(d["texto_teams"])}</pre>
<p class="note" id="msg" aria-live="polite"></p>
</section>
</main>
<div class="wide">
<section aria-labelledby="t-pp"><h2 id="t-pp">Pontos principais</h2><ul>{pontos}</ul>
<p class="note">{esc(d["nota_fontes"])}</p></section>
<section aria-labelledby="t-lk"><h2 id="t-lk">Para aprofundar</h2><ul>{links}</ul></section>
</div>
<footer>Protótipo técnico em ambiente pessoal — não constitui publicação institucional da ANA. Supervisão: José Aguiar de Lima Jr. · Gabinete/SOE/ANA · Suporte de IA.</footer>
<script>
{{const b=document.getElementById('cp'),m=document.getElementById('msg');
b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(document.getElementById('txt').textContent);m.textContent='Texto copiado. Cole no Teams com Ctrl+V.'}}catch(e){{m.textContent='Não foi possível copiar automaticamente. Selecione o texto e use Ctrl+C.'}}}});}}
</script>
</body></html>
"""


def png(svg_fixo, destino, w, h):
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    if not chrome:
        print("Aviso: Chrome não encontrado; PNG não gerado.")
        return
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "e.html"
        f.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{{margin:0;background:#fff}}svg{{display:block;width:{w}px;height:{h}px}}</style></head><body>{svg_fixo}</body></html>', encoding="utf-8")
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", f"--window-size={w},{h}",
                        f"--screenshot={destino}", f.as_uri()], check=True, capture_output=True)


def main(arq):
    d = json.loads(Path(arq).read_text(encoding="utf-8"))
    out = RAIZ / d["saida"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(pagina(d, esquema_svg(d)), encoding="utf-8")
    fixo = esquema_svg(d, tema_fixo=True)
    (out / "esquema.svg").write_text(fixo, encoding="utf-8")
    png(fixo, out / "esquema.png", d["esquema"]["largura"], d["esquema"]["altura"] + TOPO)
    (out / "texto_teams.txt").write_text(d["texto_teams"] + "\n", encoding="utf-8")
    print("Gerado em", out)


if __name__ == "__main__":
    main(sys.argv[1])
