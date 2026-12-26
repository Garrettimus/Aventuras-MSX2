# A Frequência do Outro Lado: notas técnicas

> Notas escritas durante o desenvolvimento, quando só os capítulos 1 e 2 estavam prontos. O jogo completo tem cinco capítulos.

Adventure histórico baseado no Caso das Máscaras de Chumbo. A explicação ficcional do que
aconteceu no morro vem do conto "O Caso das Máscaras de Chumbo", de Davi M. Gonzales, e só entra
a partir do Capítulo 3. Motor, compilador e interface herdados de Césio-137: O Perigo Invisível.

## Como jogar

`mascaras_chumbo.dsk`: disquete de 720 KB para MSX2 com 64 KB de RAM e drive.
O disco inicia pelo Disk BASIC: o `AUTOEXEC.BAS` roda `BLOAD"BOOT.BIN",R`.
- WebMSX: escolha uma máquina MSX2 e coloque o .dsk no drive A.
- openMSX: `openmsx -machine <MSX2 com drive> -diska mascaras_chumbo.dsk`
- Máquina real: grave a imagem num disquete de 720 KB (2DD).

Controles: setas ou joystick; direita/ESPAÇO confirma; esquerda volta.
Na lista de verbos, ESC ou botão B abre o menu SALVAR O JOGO NO DISCO.
Na abertura, CARREGAR JOGO SALVO retoma do arquivo SALVO.DAT do disquete.
Se aparecer "Pouca memoria", religue segurando CTRL (desativa o drive B e libera RAM).

## Memória e disco

| Onde | O quê |
| --- | --- |
| RAM 0x4000-0x7FFF | código (GAME.BIN), copiado pelo carregador para a RAM da página 1 |
| RAM 0x8000-0xAFFF | tabelas do roteiro (TABLES.BIN) |
| RAM 0xB000-0xBCFF | buffers de texto e de disco |
| RAM 0xC000-0xC7FF | variáveis; tratadores de erro de disco e gancho H.TIMI em 0xC6F0-0xC72F |
| VRAM 0x10000+ | todos os textos (TEXTOS.DAT), carregados na abertura |
| disco | cenários (CENAS.DAT), lidos ao entrar em cada local |

O gancho de interrupção é encadeado com o anterior (a ROM de disco usa H.TIMI para desligar o
motor) e o jogo ignora a interrupção enquanto a BDOS está ativa. Erros de disco (disquete
protegido, por exemplo) são abortados para dentro do jogo, sem cair no BASIC.

## Capítulo 1 — A remoção (21 a 23/08/1966)

Seis locais: encosta do Vintém (Rua Andrade Pinto), clareira, redação (ficção), IML, delegacia,
casa de Dona Amélia (Santa Rosa). Três fichas (objetos, bilhetes, primeiro exame), 23 anotações.
Cadeia principal: lonas -> policial (nomes) -> Dirce (leitora) -> Dona Amélia (luz às 19h) ->
delegado (objetos e bilhetes) + legista (laudo) -> Otávio manda a Campos -> fim do capítulo.

## Capítulo 2 — O último dia (26 a 29/08/1966)

Oito locais: rodoviária de Campos, oficina de Miguel, casa de Manoel,
rodoviária de Niterói, Bar e Mercearia São Jorge, Casa Brasília, Fluscop, Rua Andrade Pinto à tarde.
Duas fichas (a saída de Campos; a tarde de 17 de agosto), 19 anotações novas.
Cadeia: bilheteiro (Niterói, não São Paulo) -> Osmar -> balde de chumbo -> vizinho + esposa ->
vale do casco (jornaleiro) -> bar -> armarinho -> Fluscop -> trilha às 15h20 -> Osmar: "Atafona".
O caminho em Niterói é refeito de trás para a frente, a partir do vale do casco.

## Diferenças em relação ao motor do Césio

- Versão em disquete: sem bancos de ROM e sem senhas; salvar e carregar no disco.
- `tools/build.py` gera TEXTOS.DAT e CENAS.DAT; lê do roteiro `START_ROOM` e `UI`.
- `tools/mkdisk.py` monta os arquivos e a imagem .dsk (mtools); o setor de boot tem RET em 0x1E.
- `src/boot.s`: carregador BLOAD em 0xC800.
- `src/main.c`: o painel do mapa lista só os destinos abertos (os 13 mais recentes).

## Testes

`test/run.sh <pasta>` roda a partida dos capítulos 1 e 2 no openMSX com C-BIOS. Como não há BIOS
livre com disco, `test/bdos.tcl` simula o ambiente do Disk BASIC: atende as chamadas da BDOS com os
arquivos de `build/disk`. `test/run.sh <pasta> carregar` testa o CARREGAR JOGO SALVO.
A inicialização real pelo Disk BASIC precisa ser conferida no WebMSX ou numa máquina real.
