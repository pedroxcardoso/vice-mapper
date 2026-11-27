"""Desenha pins de pontos do GTA 6 sobre o mapa base.

Uso:
  python marcar.py --ids ovni_port_gellhorn,ovni_instalacao
  python marcar.py --categoria carro
  python marcar.py --perto 0.42,0.38 --raio 0.08
  python marcar.py --ids eclipse_velozes --capitulo 3 --saida rota.png
"""
import argparse
import json
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "data" / "pontos.json"
MAPA = RAIZ / "assets" / "mapa.png"
SAIDA = RAIZ / "saida"


def fonte(tamanho):
    for nome in ("arialbd.ttf", "DejaVuSans-Bold.ttf", "Arial Bold.ttf"):
        try:
            return ImageFont.truetype(nome, tamanho)
        except OSError:
            continue
    return ImageFont.load_default()


def mapa_base():
    if MAPA.exists():
        return Image.open(MAPA).convert("RGB")
    # Sem mapa: fundo neutro para o script continuar funcionando.
    img = Image.new("RGB", (1600, 1600), "#0f172a")
    d = ImageDraw.Draw(img)
    for i in range(0, 1600, 100):
        d.line([(i, 0), (i, 1600)], fill="#1e293b")
        d.line([(0, i), (1600, i)], fill="#1e293b")
    d.text((40, 40), "coloque o mapa em assets/mapa.png", font=fonte(36), fill="#64748b")
    return img


def pin(d, x, y, cor, numero, rotulo, escala):
    r = int(22 * escala)
    d.ellipse([x - r * 2, y - r * 2, x + r * 2, y + r * 2], outline=cor, width=max(2, int(4 * escala)))
    d.ellipse([x - r, y - r, x + r, y + r], fill=cor, outline="white", width=max(2, int(3 * escala)))
    f = fonte(int(24 * escala))
    d.text((x, y), str(numero), font=f, fill="white", anchor="mm")
    ft = fonte(int(26 * escala))
    largura = d.textlength(rotulo, font=ft)
    if x + r * 2 + 8 + largura + 10 > d.im.size[0]:
        tx, ancora = x - r * 2 - 8, "rm"  # sem espaço à direita: rótulo à esquerda
    else:
        tx, ancora = x + r * 2 + 8, "lm"
    ty = y
    caixa = d.textbbox((tx, ty), rotulo, font=ft, anchor=ancora)
    d.rounded_rectangle([caixa[0] - 10, caixa[1] - 8, caixa[2] + 10, caixa[3] + 8], radius=8, fill="#000000cc")
    d.text((tx, ty), rotulo, font=ft, fill="white", anchor=ancora)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", default="")
    ap.add_argument("--categoria", default="")
    ap.add_argument("--perto", default="", help="x,y em fração do mapa")
    ap.add_argument("--raio", type=float, default=0.08)
    ap.add_argument("--capitulo", type=int, default=99)
    ap.add_argument("--saida", default="")
    a = ap.parse_args()

    dados = json.loads(DADOS.read_text(encoding="utf-8"))
    cores = dados["categorias"]
    pontos = [p for p in dados["pontos"] if p.get("capitulo_min", 1) <= a.capitulo]

    if a.ids:
        ordem = [i.strip() for i in a.ids.split(",") if i.strip()]
        por_id = {p["id"]: p for p in pontos}
        faltando = [i for i in ordem if i not in por_id]
        if faltando:
            print("ids não encontrados (ou bloqueados pelo capítulo):", ", ".join(faltando), file=sys.stderr)
        pontos = [por_id[i] for i in ordem if i in por_id]
    if a.categoria:
        pontos = [p for p in pontos if p["categoria"] == a.categoria]
    centro = None
    if a.perto:
        cx, cy = (float(v) for v in a.perto.split(","))
        centro = (cx, cy)
        pontos = [p for p in pontos if math.dist((p["x"], p["y"]), centro) <= a.raio]
        pontos.sort(key=lambda p: math.dist((p["x"], p["y"]), centro))

    if not pontos:
        print("nenhum ponto encontrado", file=sys.stderr)
        sys.exit(1)

    img = mapa_base()
    W, H = img.size
    escala = max(W, H) / 1600
    camada = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)

    if centro:
        cx, cy, rr = centro[0] * W, centro[1] * H, a.raio * W
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline="#38bdf8", width=int(4 * escala))
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill="#38bdf8")

    if a.ids and len(pontos) > 1:
        linha = [(p["x"] * W, p["y"] * H) for p in pontos]
        d.line(linha, fill="#ffffffaa", width=int(5 * escala), joint="curve")

    for n, p in enumerate(pontos, 1):
        pin(d, p["x"] * W, p["y"] * H, cores.get(p["categoria"], "#ffffff"), n, p["nome"], escala)

    img = Image.alpha_composite(img.convert("RGBA"), camada).convert("RGB")
    SAIDA.mkdir(exist_ok=True)
    destino = Path(a.saida) if a.saida else SAIDA / ("mapa_" + "_".join(p["id"] for p in pontos)[:80] + ".png")
    img.save(destino)
    print(destino)
    for n, p in enumerate(pontos, 1):
        print(f"{n}. {p['nome']} ({p['regiao']})")


if __name__ == "__main__":
    main()
