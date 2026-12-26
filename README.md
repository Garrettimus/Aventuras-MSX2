# Aventuras para MSX2

Cinco adventures em português para **MSX2**, criados por **Garrettimus**. Cada um cabe num disquete de 720 KB, roda com 64 KB de RAM e se joga só com as setas e a barra de espaço, por menus de verbos e objetos, no espírito dos adventures brasileiros dos anos 80.

## Históricos

### [Césio-137: O Perigo Invisível](cesio-137/)

*Goiânia, 1987*

<a href="cesio-137/"><img src="cesio-137/imagens/capa.png" alt="Capa de Césio-137: O Perigo Invisível" width="320"></a>

Adventure histórico em sete capítulos sobre o acidente radiológico de Goiânia. Você é Helena Prado, repórter de um jornal da cidade, e em outubro de 1987 precisa reconstruir o caminho do material desde a origem, com documentos e visitas aos locais.

**[Conhecer o jogo](cesio-137/)** · [Disco](cesio-137/cesio137.dsk) · [Manual](cesio-137/MANUAL.md)

### [A Frequência do Outro Lado](a-frequencia-do-outro-lado/)

*Niterói, 1966*

<a href="a-frequencia-do-outro-lado/"><img src="a-frequencia-do-outro-lado/imagens/capa.png" alt="Capa de A Frequência do Outro Lado" width="320"></a>

Adventure em cinco capítulos sobre o Caso das Máscaras de Chumbo. Você é Álvaro Nogueira, repórter de um jornal fictício de Niterói, e investiga a morte de dois técnicos de televisão no Morro do Vintém.

**[Conhecer o jogo](a-frequencia-do-outro-lado/)** · [Disco](a-frequencia-do-outro-lado/mascaras_chumbo.dsk) · [Manual](a-frequencia-do-outro-lado/MANUAL.md)

## Horror

### [Zona do Silêncio](zona-do-silencio/)

*Lado oculto da Lua, 2043*

<a href="zona-do-silencio/"><img src="zona-do-silencio/imagens/capa.jpg" alt="Capa de Zona do Silêncio" width="320"></a>

Horror em cinco capítulos. A Base Dédalo, no lado oculto da Lua, parou de responder há dez dias. Você é Rafael Antunes, engenheiro brasileiro a bordo do módulo enviado para descobrir o que houve. As luzes estão acesas, as portas abertas, e não há ninguém.

**[Conhecer o jogo](zona-do-silencio/)** · [Disco](zona-do-silencio/zona_do_silencio.dsk) · [Manual](zona-do-silencio/MANUAL.md)

### [O Fantoma](o-fantoma/)

*Interior de São Paulo, 1968*

<a href="o-fantoma/"><img src="o-fantoma/imagens/capa.png" alt="Capa de O Fantoma" width="320"></a>

Horror em cinco capítulos. Um sanatório abandonado vai ser demolido, e a cidade só fala do Fantoma. O físico inglês Eliot Coverlaft desce para desmentir a lenda. Você é Ricardo, o operador de telefoto, e fica em cima, vendo só as fotos que ele manda, linha por linha.

**[Conhecer o jogo](o-fantoma/)** · [Disco](o-fantoma/o_fantoma.dsk) · [Manual](o-fantoma/MANUAL.md)

### [Brasirooms](brasirooms/)

*São Paulo, 1986*

<a href="brasirooms/"><img src="brasirooms/imagens/capa.jpg" alt="Capa de Brasirooms" width="320"></a>

Horror em cinco capítulos. Você é David, vigia noturno do Edifício Copan, em agosto de 1986. Há três noites, alguma coisa zumbe no subsolo. Com o vizinho, o Prof. Romero, recém-chegado da Universidade Miskatonic, você abre uma parede e acha uma sala esquecida e uma caixa de fitas VHS, gravadas entre 1983 e 1987.

**[Conhecer o jogo](brasirooms/)** · [Disco](brasirooms/brasirooms.dsk) · [Manual](brasirooms/MANUAL.md)

## Como jogar

1. Abra a pasta do jogo e baixe o arquivo `.dsk`. Para baixar tudo de uma vez, use o botão verde **Code** e depois **Download ZIP**.
2. No [WebMSX](https://webmsx.org), escolha uma máquina MSX2 e ponha o disco no drive A. Num MSX2 real, grave a imagem num disquete de 720 KB.
3. Ligue o micro. O jogo inicia sozinho e salva no próprio disquete.

No WebMSX, salve a imagem do disco antes de fechar o navegador, para não perder o jogo salvo.

## Como compilar

O código de cada jogo está na pasta `fonte`: roteiro em Python, motor em C e Z80. No Ubuntu ou Debian:

```sh
sudo apt install sdcc mtools python3-pil python3-numpy xfonts-base fonts-dejavu
sh fonte/build.sh
```

O disquete sai em `fonte/build/`. Os jogos foram compilados com o SDCC 4.2.0.

## Licença

Você pode jogar, ver o código e repassar os jogos como eles são, com crédito e sem fins comerciais. Não pode distribuir versões modificadas. Veja [LICENSE.md](LICENSE.md) (CC BY-NC-ND 4.0), que também lista o que é de outros autores.
