#!/bin/sh
# Compila a versão em disquete (MSX2, 64 KB, Disk BASIC) e gera build/mascaras_chumbo.dsk
set -e
cd "$(dirname "$0")"
python3 tools/build.py
mkdir -p build/obj
sdasz80 -o build/obj/crt0.rel src/crt0.s
sdcc -mz80 --opt-code-size -Igen -c src/main.c -o build/obj/main.rel
sdcc -mz80 --opt-code-size -Igen -c gen/tables.c -o build/obj/tables.rel
sdcc -mz80 --opt-code-size --constseg TABLES -Igen -c gen/rules.c -o build/obj/rules.rel
sdcc -mz80 --sdcccall 0 -c src/pt3/PT3player.c -o build/obj/pt3player.rel
sdcc -mz80 --sdcccall 0 -c src/pt3/AY38910BF.c -o build/obj/ay38910bf.rel
sdcc -mz80 --no-std-crt0 --code-loc 0x4040 --data-loc 0xC000 -Wl-b_TABLES=0x8000 \
     build/obj/crt0.rel build/obj/main.rel build/obj/tables.rel build/obj/rules.rel build/obj/pt3player.rel build/obj/ay38910bf.rel -o build/obj/game.ihx
sdasz80 -o build/obj/boot.rel src/boot.s
sdldz80 -i build/obj/boot.ihx build/obj/boot.rel >/dev/null
python3 tools/mkdisk.py
