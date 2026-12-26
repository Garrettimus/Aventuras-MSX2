# -*- coding: utf-8 -*-
"""Teste no WebMSX (BIOS e Disk ROM reais, MSX2): o disquete inicia pelo Disk
BASIC (AUTOEXEC.BAS), chega ao título, começa um jogo, salva pelo menu do ESC,
mostra a primeira imagem em varredura lenta (o cartão-postal da Luna 3),
reinicia a máquina e carrega o jogo salvo.

Uso: python3 test/webmsx_test.py URL_DO_WEBMSX URL_DO_DSK PASTA_DE_SAIDA
"""
import sys, time
from playwright.sync_api import sync_playwright

base, dsk, out = sys.argv[1], sys.argv[2], sys.argv[3]
url = "%s?MACHINE=MSX2E&DISK=%s" % (base, dsk)

def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome",
                              args=["--autoplay-policy=no-user-gesture-required", "--no-sandbox"])
        pg = b.new_page(viewport={"width": 1100, "height": 900})
        logs = []
        pg.on("console", lambda m: logs.append(m.text))
        pg.goto(url)
        n = [0]
        def shot(tag, wait=0.0):
            time.sleep(wait)
            n[0] += 1
            pg.screenshot(path="%s/%02d_%s.png" % (out, n[0], tag))
        def key(k, times=1, gap=0.35):
            for _ in range(times):
                pg.keyboard.down(k); time.sleep(0.09); pg.keyboard.up(k); time.sleep(gap)
        time.sleep(3)
        pg.mouse.click(550, 400)      # foco no emulador
        shot("boot", 12)              # Disk BASIC -> AUTOEXEC.BAS -> CARREGANDO -> título
        shot("titulo", 6)
        def norm():                   # volta à lista de verbos, se uma lista ficou aberta
            key("ArrowLeft")
        key("Space")                  # NOVO JOGO
        time.sleep(1.0); key("Space", 6, 0.8)   # prólogo: 6 páginas; depois o disco
        shot("pouso_cap1", 1.5)
        key("Space", 6, 0.8)          # abertura do capítulo 1: 6 páginas
        shot("pouso", 1.5)
        key("Escape"); shot("menu", 1)
        key("Space"); shot("salvo", 4)  # SALVAR O JOGO NO DISCO
        key("Space", 1, 0.8); norm()
        # CONVERSAR (verbo 2) -> canal da tripulação (7º item): 3 páginas
        key("ArrowDown"); key("Space"); key("ArrowDown", 6); key("Space")
        key("Space", 3, 0.7); norm()
        # IR (verbo 6) -> módulos da Base Dédalo: eclusa, 3 páginas
        key("ArrowDown", 4); key("Space"); key("Space", 1, 3.0)   # o disco lê o cenário
        key("Space", 3, 0.8); norm()
        shot("eclusa", 2)
        # IR -> porta do alojamento: 2 páginas
        key("Space"); key("Space", 1, 3.0); key("Space", 2, 0.8); norm()
        shot("alojamento", 2)
        # EXAMINAR (verbo 1) -> armário de Carlos (4º item): imagem linha por linha
        key("ArrowUp", 5); key("Space"); key("ArrowDown", 3); key("Space", 1, 0.2)
        shot("luna3_chegando", 4)
        shot("luna3_completa", 6)
        key("Space", 4, 0.7); norm()
        shot("depois_da_imagem", 2)
        # desliga e liga a máquina (F11) e carrega o jogo salvo
        key("F11", 1, 1.0); key("F11", 1, 0.5)
        shot("religada", 15)
        shot("titulo2", 6)
        key("ArrowDown"); key("Space")
        shot("carregado", 4)
        open(out + "/console.txt", "w").write("\n".join(logs))
        b.close()

main()
