# BRASIROOMS (MSX2)

Adventure de horror em 5 capítulos. São Paulo, agosto de 1986. David, vigia
noturno do Edifício Copan, ouve um zumbido no subsolo. Com o vizinho, o
Prof. Romero (de volta da Universidade Miskatonic), quebra uma parede e acha
uma sala esquecida e uma caixa de fitas VHS de 1983 a 1987, gravadas por
Ivan Beck, da Atalaia Sondagens (fictícia), ligada ao Programa Nuclear
Paralelo.

Ficção com fatos documentados: o Copan, o Programa Paralelo (o poço Tango, na
Serra do Cachimbo), o Castelinho da Rua Apa e a origem da foto dos Backrooms
estão nas fichas, com fontes.

## Compilar
    sh build.sh            # gera build/brasirooms.dsk
    python3 test/check_script.py
    python3 test/solucao.py check
    sh test/run.sh /tmp/x 3        # partida automática no openMSX
    sh test/run.sh /tmp/x manual   # solução canônica com capturas

## Motor
O dos adventures anteriores (SCREEN 5, roteiro em Python), com:
- fitas VHS (`TAPES` no roteiro, `special="FITA:<id>"` numa regra): quadros
  que entram rolando (registrador 23), faixas de tracking, tremor horizontal
  (registrador 18), luz piscando (paleta), data carimbada e contador; chiado e
  zumbido de reator no PSG;
- cenas amarelas (`SCENE_FX` 3): os Backrooms trocam a paleta dos cinzas;
- na abertura, o zumbido e o chiado no lugar de música.

Créditos: Garrettimus e I.A. · Agradecimentos a Kane Parsons e a todos que
contribuem com o lore dos Backrooms · Prof. Romero: "The Transition of Juan
Romero", de H. P. Lovecraft · David: um amigo do autor.
