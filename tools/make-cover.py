#!/usr/bin/env python3
"""Monta a capa de notícia do blog: arte de fundo + logo real da empresa.

Uso:
    python3 tools/make-cover.py fundo.webp logo.png saida.webp
    python3 tools/make-cover.py fundo.webp --no-logo saida.webp

Regras do padrão de capa (ver IMAGENS.md):
- Saída sempre 1200x630 (formato do og:image e do Facebook).
- A arte de fundo NUNCA traz texto: o gerador cria só a ilustração.
- O logo é o arquivo REAL da empresa (Wikimedia Commons, press kit
  oficial ou site da empresa), nunca desenhado por IA — IA deforma logos.
- O logo vai num selo (chip) arredondado no canto inferior esquerdo,
  com cor escolhida pela luminosidade do logo: logo escuro -> selo claro,
  logo claro -> selo escuro. Nunca alterar as cores nem esticar o logo.
- Sem texto na capa: o título vai no texto do post, não na imagem.
"""
import argparse
import sys

from PIL import Image, ImageDraw, ImageOps

W, H = 1200, 630
LOGO_H = 150          # altura do logo dentro do selo
PAD = 26              # margem do selo até a borda da capa
CHIP_PAD = 18         # respiro entre logo e borda do selo
RADIUS = 20


def cover_crop(im, w, h):
    return ImageOps.fit(im.convert("RGB"), (w, h), Image.LANCZOS)


def trim_transparent(im):
    """Corta as bordas totalmente transparentes (logos com margem)."""
    bbox = im.getchannel("A").getbbox()
    return im.crop(bbox) if bbox else im


def logo_is_dark(logo):
    """Decide pela luminosidade média dos pixels opacos do logo."""
    small = logo.convert("RGBA").resize((64, 64))
    px = small.getdata()
    total, n = 0, 0
    for r, g, b, a in px:
        if a > 128:
            total += 0.299 * r + 0.587 * g + 0.114 * b
            n += 1
    return (total / n) < 128 if n else True


def main():
    ap = argparse.ArgumentParser(description="Monta capa 1200x630 com logo.")
    ap.add_argument("background")
    ap.add_argument("logo", nargs="?")
    ap.add_argument("output")
    ap.add_argument("--no-logo", action="store_true")
    ap.add_argument("--logo-height", type=int, default=LOGO_H)
    args = ap.parse_args()

    bg = cover_crop(Image.open(args.background), W, H)

    if not args.no_logo:
        if not args.logo:
            ap.error("informe o logo ou use --no-logo")
        logo = trim_transparent(Image.open(args.logo).convert("RGBA"))
        ratio = args.logo_height / logo.height
        logo = logo.resize(
            (max(1, round(logo.width * ratio)), args.logo_height),
            Image.LANCZOS,
        )
        dark = logo_is_dark(logo)
        chip_fill = (255, 255, 255, 235) if dark else (11, 18, 32, 215)
        chip_w = logo.width + 2 * CHIP_PAD
        chip_h = logo.height + 2 * CHIP_PAD
        x0, y0 = PAD, H - PAD - chip_h
        chip = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(chip)
        d.rounded_rectangle(
            [x0, y0, x0 + chip_w, y0 + chip_h], radius=RADIUS, fill=chip_fill
        )
        bg = Image.alpha_composite(bg.convert("RGBA"), chip)
        bg.paste(logo, (x0 + CHIP_PAD, y0 + CHIP_PAD), logo)

    bg.convert("RGB").save(args.output, "WEBP", quality=85, method=6)
    print(f"ok: {args.output} ({W}x{H})")


if __name__ == "__main__":
    sys.exit(main())
