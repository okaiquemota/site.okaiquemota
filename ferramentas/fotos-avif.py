"""Gera a versão AVIF de cada foto do site (uns 40% menor que o JPG, com a mesma cara).

O HTML usa <picture>: quem abre num navegador que entende AVIF (quase todos) baixa o .avif;
os outros, o .jpg de sempre. Por isso o .jpg continua no lugar e as duas versões andam juntas.

Rode depois de colocar ou trocar fotos em img/ (ou a assinatura/kaique.jpg da /eu):

    pip install pillow   (a versão 11 ou mais nova já lê e grava AVIF)
    python3 ferramentas/fotos-avif.py

Só gera o .avif que falta ou que ficou mais velho que o .jpg. As prévias do WhatsApp
(compartilhar.jpg) ficam de fora: o WhatsApp não lê AVIF.
"""
import glob
import os
import sys

from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUALIDADE = 60  # no AVIF, 60 fica igual ao JPG de 85 a olho nu

fotos = glob.glob(os.path.join(RAIZ, 'img', '*.jpg')) + [os.path.join(RAIZ, 'assets', 'img', 'kaique.jpg')]
feitas = 0
for jpg in sorted(fotos):
    if os.path.basename(jpg).startswith('compartilhar'):
        continue
    avif = jpg[:-4] + '.avif'
    if os.path.exists(avif) and os.path.getmtime(avif) >= os.path.getmtime(jpg):
        continue
    with Image.open(jpg) as im:
        im.save(avif, 'AVIF', quality=QUALIDADE, speed=4)
    antes, depois = os.path.getsize(jpg), os.path.getsize(avif)
    print(f'{os.path.relpath(avif, RAIZ)}: {antes // 1024} KB -> {depois // 1024} KB')
    feitas += 1

print(f'{feitas} foto(s) gerada(s).' if feitas else 'Tudo em dia.', file=sys.stderr)
