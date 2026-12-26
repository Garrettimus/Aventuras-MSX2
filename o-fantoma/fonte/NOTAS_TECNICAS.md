# O FANTOMA (interior de São Paulo, 1968) - MSX2, disquete

Adventure de horror em 5 capítulos. Ricardo, operador de telefoto, fica na casa
do zelador; o físico Eliot Coverlaft (sotaque britânico, cético, chama-o de
"Richard") desce ao sanatório abandonado e manda fotos instantâneas por telefoto,
linha por linha, com o som de 1.800 Hz. Inspirado em "The Statement of Randolph
Carter" (Lovecraft, 1920); personagens do conto "Linha por Linha", de M. V. Garrett.

    sh build.sh                    # gera build/o_fantoma.dsk
    python3 test/check_script.py   # verifica o roteiro
    python3 test/autosolve.py      # resolve sozinho

Motor: o de Zona do Silêncio, com quatro mudanças:
- na abertura, o sinal de telefoto em loop no lugar da música;
- som de telefoto (portadora de 1.800 Hz em AM, volume pelo brilho da linha);
- o botão acelera uma foto que está chegando;
- foto já recebida aparece de uma vez ao rever.

## Caminho resumido

1. Praça: CONVERSAR lavadeira, coveiro, ex-atendente (depois do coveiro), carro do jornal. IR sanatório.
2. Casa do zelador: EXAMINAR receptor e planta; CONVERSAR telefone; IR portão.
3. Caldeiras: EXAMINAR chaminé, depois canos (gritos desmentidos).
   Corredor das celas: CONSULTAR arquivo (horário do trem), EXAMINAR janela (luz desmentida).
   Enfermaria: CONVERSAR telefone.
4. Necrotério: CONSULTAR arquivo (livro de remessa), CONVERSAR telefone.
   Anatomia: EXAMINAR quadro, CONVERSAR telefone.
5. Escada, sala do cobalto, sala do fantoma: EXAMINAR fantoma; CONSULTAR arquivo;
   EXAMINAR fatias; CONVERSAR telefone. IR porta entreaberta.
6. Sala do fundo: EXAMINAR a outra mesa e as marcas; CONVERSAR telefone duas vezes.

Créditos: Garrettimus e I.A. · Personagens: M. V. Garrett.
Abertura: em vez de música, o sinal de uma telefoto em loop, gerado no PSG.
