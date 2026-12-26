# Zona do Silêncio (lado oculto da Lua, 2043) - MSX2, disquete

Adventure de horror em 5 capítulos. Ficção com fatos documentados, baseada nos contos
"E Quando o Céu se Abriu" e "Linha por Linha", de M. V. Garrett. Motor, compilador e
interface herdados de Césio-137 e de A Frequência do Outro Lado (Máscaras de Chumbo).

## Como jogar

`zona_do_silencio.dsk`: disquete de 720 KB para MSX2 com 64 KB de RAM e drive.
O disco inicia pelo Disk BASIC: o `AUTOEXEC.BAS` roda `BLOAD"BOOT.BIN",R`.
- WebMSX: escolha uma máquina MSX2 e coloque o .dsk no drive A.
- openMSX: `openmsx -machine <MSX2 com drive> -diska zona_do_silencio.dsk`
- Máquina real: grave a imagem num disquete de 720 KB (2DD).

Controles: setas ou joystick; direita/ESPAÇO confirma; esquerda volta.
Na lista de verbos, ESC ou botão B abre o menu SALVAR O JOGO NO DISCO.
Na abertura, CARREGAR JOGO SALVO retoma do arquivo SALVO.DAT do disquete.
Se aparecer "Pouca memoria", religue segurando CTRL (desativa o drive B e libera RAM).

## Regras da reconstituição

- Todas as pessoas de 2043 são fictícias. Pessoas reais citadas nas fichas aparecem sem
  nome, no papel que tiveram, sem falas atribuídas.
- Os cenários não mostram pessoas: só lugares e objetos.
- Etiquetas: [FATO] com fonte, [DIVERG] fontes divergem, [RECONST] reconstituição,
  [FICÇÃO] criado para a narrativa. Fontes nas fichas e em `script/cap1.py`.

## Estrutura

| Pasta | O quê |
| --- | --- |
| `script/cap1.py` a `cap5.py` | roteiro: salas, objetos, regras, anotações, fichas, mapa |
| `tools/art.py` | cenários (tons de cinza, pontilhado ordenado; verde só na luz da criatura) |
| `tools/build.py` | gera TEXTOS.DAT, CENAS.DAT e as tabelas em C |
| `tools/mkdisk.py` | monta o disquete (mtools); setor de boot com RET em 0x1E |
| `src/main.c` | motor (SCREEN 5, interface de verbos e listas, BDOS, SSTV, sons de rádio e cabine) |
| `src/boot.s`, `src/crt0.s` | carregador BLOAD e início |

Compilar: `sh build.sh` (Python 3 com Pillow e NumPy, SDCC 4.2, mtools).

## Novidades no motor

- **Rádio e cabine na abertura**, no lugar de música: ventiladores, bomba, relés, voz abafada e os
  bipes Quindar das missões Apollo (250 ms; 2525 Hz ao abrir e 2475 Hz ao fechar a transmissão,
  que no PSG saem a 2542 e 2486 Hz).
- **Falas pelo rádio**: `falas()` em `tools/build.py` marca as páginas faladas por Houston (com os
  bipes) e pela tripulação (só a voz e um estalo). A duração segue o texto, e a mesma frase soa
  sempre igual.
- **Transmissão em varredura lenta**: cenas marcadas em `art.SCENE_FX` chegam linha por
  linha, com o som do SSTV no PSG (sincronismo de 1200 Hz e tom de 1500 a 2300 Hz conforme
  o brilho da linha).
- **Paleta por cena**: `SCENE_FX = 2` troca, só durante a imagem, as cores 3, 4, 6, 8, 9,
  11 e 13 pela paleta `PAL_SSTV` (a caixa de mensagens não usa essas cores).
- **Mapa que esconde**: cada destino tem uma marca opcional que o esconde (locais de
  capítulos passados saem do mapa).
- Salvamento com assinatura `ZS` (não carrega jogos salvos de outros títulos).

## Cuidados técnicos mantidos

- A chamada à BDOS preserva IX/IY (sem isso, trava em MSX real e no WebMSX).
- A lista do mapa e as listas de objetos têm 32 posições.
- O gancho H.TIMI é encadeado com o anterior e o jogo ignora a interrupção durante a BDOS.

## Testes

- `python3 test/check_script.py`: verificações estáticas do roteiro.
- `python3 test/autosolve.py`: resolve o jogo sozinho no simulador com várias sementes.
- `python3 test/solucao.py check`: a solução canônica, com 100% das anotações, nos dois finais.
- `python3 test/solucao.py md`: gera o roteiro de finalização.
- `test/run.sh <pasta> A|B|itch|<semente>`: partida no openMSX com C-BIOS; `test/bdos.tcl`
  simula a BDOS do Disk BASIC. `A` e `B` jogam a solução até cada final, salvam no meio e
  carregam no fim; `python3 test/compare.py <pasta>` confere com o simulador.
- `python3 test/webmsx_test.py <url do WebMSX> <url do .dsk> <pasta>`: no WebMSX, com BIOS
  e Disk ROM reais: inicia pelo AUTOEXEC.BAS, salva, mostra uma transmissão, desliga e
  liga a máquina e carrega o jogo salvo.

## Créditos

Roteiro, motor e cenários: Garrettimus e I.A. · Contos: M. V. Garrett · Inspiração: Cesar Chiozzo.
