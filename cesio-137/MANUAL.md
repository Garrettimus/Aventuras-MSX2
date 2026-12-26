<img src="imagens/manual/01.png" alt="" width="459">

# Césio-137: O Perigo Invisível

*Um adventure histórico para MSX2 · Goiânia, 1987*

10 de Dezembro de 2026 · Marcus Garrett (Garrettimus)

<img src="imagens/manual/02.png" alt="" width="520">

## Apresentação

Césio-137: O Perigo Invisível é um adventure histórico para MSX2, em sete capítulos, sobre o acidente radiológico de Goiânia, em 1987. Você é Helena Prado, repórter de um jornal da cidade. Helena e o jornal são fictícios.

O acidente é real. Em setembro de 1987, uma fonte de césio-137 foi retirada de um equipamento de radioterapia abandonado no antigo Instituto Goiano de Radioterapia. A cápsula foi desmontada e o material passou por casas e ferros-velhos antes que alguém soubesse o perigo. Quatro pessoas morreram em decorrência da contaminação, e centenas foram atingidas.

<img src="imagens/manual/03.png" alt="" width="360">

*O invólucro do equipamento, desenhado a partir de fotografias de referência.*

A sua pauta, em outubro de 1987, é reconstruir o caminho do material desde a origem, com documentos e visitas aos locais. O jogo não põe na boca de ninguém palavras que não estejam registradas. Os cenários são ilustrações próprias, feitas a partir de fotografias de referência, e não mostram pessoas.

## Requisitos e carregamento

O jogo vem num disquete de 720 KB e roda em qualquer MSX2 com unidade de disquete de dupla face e 64 KB de RAM. Ele inicia sozinho pelo Disk BASIC, sem MSX-DOS.

| **Item**         | **Exigência**                                      |
|------------------|----------------------------------------------------|
| Computador       | MSX2, MSX2+ ou turbo R                             |
| Memória          | 64 KB de RAM                                       |
| Unidade de disco | 3½” de dupla face (720 KB)                         |
| Controle         | Teclado ou joystick na porta 1                     |
| Vídeo            | 50 ou 60 Hz (a música mantém o andamento nos dois) |

**Num MSX real:** grave a imagem cesio137.dsk num disquete de 720 KB, coloque na unidade A e ligue o computador.

**Em emuladores (WebMSX, openMSX, blueMSX):** escolha uma máquina MSX2 com unidade de disquete, insira a imagem na unidade A e reinicie.

Durante a carga aparece a tela CARREGANDO…, com uma barra de progresso. Depois vem a tela inicial, com música.

<img src="imagens/manual/04.png" alt="" width="300">

*A tela de carga.*

Se aparecer um aviso de memória insuficiente, desligue o computador e ligue de novo segurando a tecla CTRL. Isso desativa a segunda unidade de disco e libera a memória de que o jogo precisa.

## Controles e interface

Tudo se faz com as setas e uma tecla de confirmação; não há nada para digitar.

| **Ação**                    | **Teclado**                   | **Joystick**           |
|-----------------------------|-------------------------------|------------------------|
| Mover a seleção             | Setas para cima e para baixo  | Para cima e para baixo |
| Confirmar                   | ESPAÇO ou seta para a direita | Botão A ou direita     |
| Voltar à lista de verbos    | Seta para a esquerda          | Esquerda               |
| Abrir o menu (salvar)       | ESC ou BS, na lista de verbos | Botão B                |
| Avançar uma página de texto | ESPAÇO                        | Botão A                |

No alto da tela ficam o nome do local e a data; no meio, o cenário; embaixo, a lista de verbos e a lista do que existe no local. Para agir, escolha um verbo e depois o objeto:

<img src="imagens/manual/05.png" alt="" width="560">

*A tela do jogo: 1 local e data · 2 cenário · 3 verbos · 4 o que há no local.*

- **EXAMINAR**: olhar com atenção um objeto ou lugar.

- **CONVERSAR**: falar com alguém no local.

- **PEGAR**: levar ou recolher algo.

- **USAR**: escolha primeiro um item que você carrega, depois onde usá-lo.

- **CONSULTAR**: abrir as fichas documentais ligadas a um lugar ou objeto. É o verbo mais importante do jogo.

- **IR**: caminhar para uma saída visível, como a abertura do prédio do IGR.

- **INVENTÁRIO**: ver os itens que você carrega (câmera, caderno, mapa, crachá).

- **MAPA**: viajar para os lugares já conhecidos.

- **CADERNO**: ler tudo o que você anotou.

O mapa só mostra os destinos abertos. Um lugar novo aparece quando uma ficha ou uma conversa leva até ele.

## Fato, reconstituição e ficção

Cada informação do jogo vem marcada com uma etiqueta colorida, para você saber o que é documentado e o que foi criado.

| **Etiqueta** | **Cor**  | **Significado**                                                                  |
|--------------|----------|----------------------------------------------------------------------------------|
| \[FATO\]     | verde    | Documentado, com fonte (AIEA, CNEN, Governo de Goiás, MPF)                       |
| \[DIVERG\]   | amarelo  | As fontes discordam; o jogo mostra as versões, como as datas da retirada da peça |
| \[RECONST\]  | azul     | Reconstituição plausível do que não ficou registrado                             |
| \[FICÇÃO\]   | vermelho | Criado para a narrativa, como Helena e o jornal                                  |

As descobertas vão para o **caderno de investigação**, com as mesmas etiquetas; são 92 anotações ao todo. O aviso ANOTADO, no alto da tela, indica cada anotação nova. As fichas documentais abertas com CONSULTAR trazem o detalhe de cada etapa e as fontes.

<img src="imagens/manual/06.png" alt="" width="340">

*Uma informação marcada como \[RECONST\].*

## Salvar e carregar

O jogo salva no próprio disquete, num arquivo chamado SALVO.DAT. Há uma posição salva por disquete; cada novo salvamento substitui o anterior.

**Para salvar:** com a seleção na lista de verbos, aperte ESC (ou o botão B) e escolha SALVAR O JOGO NO DISCO. A mensagem “Jogo salvo no disquete.” confirma. Ficam guardados o local, as descobertas e todas as anotações.

**Para carregar:** na tela inicial, escolha CARREGAR JOGO SALVO.

<img src="imagens/manual/07.png" alt="" width="300">

*O menu aberto com ESC ou o botão B.*

| **Mensagem**                     | **O que fazer**                                                                |
|----------------------------------|--------------------------------------------------------------------------------|
| Não foi possível salvar          | Tire a proteção contra gravação do disquete ou verifique se ele não está cheio |
| Não há jogo salvo neste disquete | Ainda não há salvamento; comece um NOVO JOGO                                   |
| O jogo salvo é de outra versão   | O salvamento veio de outra versão do jogo e não pode ser usado                 |

A versão em disquete não usa as senhas de capítulo da versão em cartucho. Em emuladores, o salvamento fica dentro da imagem do disquete; no WebMSX, salve a imagem modificada (menu da unidade A) para não perder o jogo ao fechar o navegador.

## Os sete capítulos

A investigação acontece em outubro de 1987 e termina dez anos depois, em 1997. Cada capítulo começa sozinho quando o anterior se completa.

<img src="imagens/manual/08.png" alt="" width="500">

*O brilho azul no escuro do ferro-velho.*

| **Capítulo**                  | **Onde começa**              | **Do que trata**                                       |
|-------------------------------|------------------------------|--------------------------------------------------------|
| 1\. O equipamento abandonado  | Antigo IGR, Av. Paranaíba    | O prédio em ruínas e o equipamento que ficou para trás |
| 2\. A primeira desmontagem    | Rua 57, Setor Central        | Para onde a peça foi levada e o que aconteceu com ela  |
| 3\. O brilho azul             | Rua 26-A, Setor Aeroporto    | O ferro-velho e o pó que brilhava no escuro            |
| 4\. A contaminação se espalha | Rua P-19, Setor Funcionários | Os caminhos do material por outros ferros-velhos       |
| 5\. O alerta                  | Vigilância Sanitária         | O dia em que a cidade descobriu o perigo               |
| 6\. A emergência              | Estádio Olímpico             | A triagem da população e a descontaminação             |
| 7\. O legado                  | Abadia de Goiás, 1997        | O depósito definitivo e a reportagem final             |

O jogo tem um final, a reportagem de Helena, seguido da tela Em Memória.

## Créditos

| **Função**                     | **Nome**                                                  |
|--------------------------------|-----------------------------------------------------------|
| Criação, roteiro e direção     | Garrettimus                                               |
| Programação, cenários e textos | Garrettimus e I.A. (Claude, da Anthropic)                 |
| Música                         | Pedro Pimenta                                             |
| Inspiração                     | Cesar Chiozzo                                             |
| Tocador de música PT3          | S.V. Bulba (Vortex Tracker II), Dioniso, SapphiRe e mvac7 |

Fontes históricas: relatório da AIEA sobre o acidente de Goiânia, CNEN e CRCN-CO, Governo de Goiás e Ministério Público Federal. Os cenários foram desenhados a partir de fotografias de referência dos locais.

© 2026 Garrettimus.

## Roteiro de finalização

**Atenção: esta seção revela toda a solução.** Os passos abaixo levam ao final e coletam as 92 anotações. “MAPA \> X” significa abrir o mapa e viajar para X; “USAR A \> B” significa escolher o item A e depois o alvo B.

### Capítulo 1 — O equipamento abandonado

<img src="imagens/manual/09.png" alt="" width="320">

*A sala remanescente do antigo IGR.*

1.  Antigo IGR: EXAMINAR \> paredes do antigo IGR. USAR Câmera fotográfica \> paredes do antigo IGR.

2.  CONSULTAR \> abertura grande. CONVERSAR \> morador.

3.  EXAMINAR \> abertura grande. Depois IR \> abertura grande.

4.  Sala remanescente: EXAMINAR \> lugar do equipamento. Depois CONSULTAR \> lugar do equipamento.

5.  CONSULTAR \> saída (o caminho da peça).

### Capítulo 2 — A primeira desmontagem

<img src="imagens/manual/10.png" alt="" width="320">

*Rua 57, Setor Central.*

1.  MAPA \> Rua 57 – casa de Roberto: USAR Câmera fotográfica \> tapumes.

2.  CONVERSAR \> vizinha. CONSULTAR \> tapumes. CONSULTAR \> casa atrás dos tapumes.

### Capítulo 3 — O brilho azul

<img src="imagens/manual/11.png" alt="" width="320">

*O ferro-velho da Rua 26-A.*

1.  MAPA \> Ferro-velho, Rua 26-A: CONVERSAR \> dono do bar. CONSULTAR \> muro do ferro-velho.

2.  MAPA \> Redação do jornal: CONSULTAR \> arquivo de fichas.

### Capítulo 4 — A contaminação se espalha

<img src="imagens/manual/12.png" alt="" width="320">

*O ferro-velho da Rua P-19.*

1.  MAPA \> Ferro-velho, Rua P-19: CONSULTAR \> fardos de papel. CONSULTAR \> portão.

2.  MAPA \> Ferro-velho de Ivo, Rua 6: CONSULTAR \> lote do ferro-velho.

3.  MAPA \> Redação do jornal: CONSULTAR \> arquivo de fichas.

### Capítulo 5 — O alerta

<img src="imagens/manual/13.png" alt="" width="320">

*A Vigilância Sanitária.*

1.  MAPA \> Vigilância Sanitária: CONSULTAR \> pátio de entrada, CONSULTAR \> janelas do térreo, CONSULTAR \> sobrado.

### Capítulo 6 — A emergência

<img src="imagens/manual/14.png" alt="" width="320">

*O Estádio Olímpico.*

1.  MAPA \> Estádio Olímpico: CONVERSAR \> senhora na fila. CONSULTAR \> filas. CONSULTAR \> tendas.

2.  MAPA \> Rua 57 – fim de 1987: CONSULTAR \> escombros. CONSULTAR \> tambores.

### Capítulo 7 — O legado

<img src="imagens/manual/15.png" alt="" width="320">

*O depósito em Abadia de Goiás.*

1.  MAPA \> Abadia de Goiás (1997): CONSULTAR \> depósito.

2.  MAPA \> Redação – 1997: CONSULTAR \> mesa de Helena, CONSULTAR \> arquivo de fichas, CONSULTAR \> mapa na parede.

3.  USAR Caderno de anotações \> máquina de escrever. Helena fecha a reportagem; o jogo mostra o texto final, a ficha de encerramento e a tela Em Memória, e volta à tela inicial.

A reportagem só pode ser fechada depois de consultar a mesa de Helena e o mapa na parede, na Redação de 1997.

## Dicas

<img src="imagens/manual/16.png" alt="" width="400">

- **CONSULTAR é o verbo-chave.** Quase todo avanço vem de uma ficha documental. Em cada local, consulte tudo o que aparece na lista.

- **Olhe antes de entrar.** No antigo IGR, a abertura só leva para dentro depois que você a examina.

- **Volte à Redação.** O arquivo de fichas do jornal muda conforme a investigação avança e abre novos destinos no mapa.

- **Leia o caderno quando travar.** As anotações mais recentes apontam para o próximo local.

- **Fotografe.** A câmera rende anotações próprias no IGR e na Rua 57.

- **Repare nas etiquetas \[DIVERG\].** Elas mostram onde as fontes oficiais discordam, como as datas da retirada da peça e da carcaça.

- **Não há como perder.** Uma ação errada só gera uma resposta curta; experimente à vontade.

- **Salve ao mudar de capítulo.** Um salvamento por capítulo deixa você reler as fichas de cada etapa quando quiser.
