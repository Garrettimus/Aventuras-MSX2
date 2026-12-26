<img src="imagens/manual/01.png" alt="" width="459">

# A Frequência do Outro Lado

*Um adventure histórico para MSX2 · Niterói, 1966*

10 de Dezembro de 2026 · Marcus Garrett (Garrettimus)

<img src="imagens/manual/02.png" alt="" width="520">

## Apresentação

A Frequência do Outro Lado é um adventure histórico para MSX2, em cinco capítulos, sobre o Caso das Máscaras de Chumbo. Você é Álvaro Nogueira, repórter da Gazeta Fluminense, um jornal fictício de Niterói, em agosto e setembro de 1966.

O caso é real. Em 20 de agosto de 1966, os corpos de Miguel José Viana e Manoel Pereira da Cruz, técnicos de televisão de Campos dos Goytacazes, foram vistos no alto do Morro do Vintém, em Niterói. Ao lado deles havia duas máscaras de chumbo e um bilhete. A causa das mortes nunca foi determinada.

<img src="imagens/manual/03.png" alt="" width="360">

*As duas máscaras de chumbo, numeradas pela perícia (ilustração do jogo).*

O jogo segue os registros da época até onde eles vão: datas, lugares, objetos apreendidos e o texto dos bilhetes. A partir daí, a história adota a explicação ficcional do conto *O Caso das Máscaras de Chumbo*, de Davi M. Gonzales. As vítimas aparecem com os nomes verdadeiros. As demais pessoas reais aparecem nos seus papéis verdadeiros (delegado, legista, testemunhas), mas com nomes fictícios.

Este jogo é dedicado à memória de Miguel e Manoel e às suas famílias.

## Requisitos e carregamento

O jogo vem num disquete de 720 KB e roda em qualquer MSX2 com unidade de disquete de dupla face e 64 KB de RAM. Não precisa de MSX-DOS: ele inicia sozinho pelo Disk BASIC.

| **Item**         | **Exigência**                                      |
|------------------|----------------------------------------------------|
| Computador       | MSX2, MSX2+ ou turbo R                             |
| Memória          | 64 KB de RAM                                       |
| Unidade de disco | 3½" de dupla face (720 KB)                         |
| Controle         | Teclado ou joystick na porta 1                     |
| Vídeo            | 50 ou 60 Hz (a música mantém o andamento nos dois) |

**Num MSX real:** grave a imagem mascaras_chumbo.dsk num disquete de 720 KB, coloque na unidade A e ligue o computador. O disquete carrega o jogo sozinho.

**Em emuladores (WebMSX, openMSX, blueMSX):** escolha uma máquina MSX2 com unidade de disquete, insira a imagem na unidade A e reinicie.

Durante a carga aparece a tela CARREGANDO..., com uma barra de progresso. Em seguida vem a tela inicial, com música.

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

A tela tem três partes. No alto ficam o nome do local e a data. No meio fica o cenário. Embaixo, à esquerda, fica a lista de verbos; à direita, a lista do que existe no local.

<img src="imagens/manual/05.png" alt="" width="560">

*A tela do jogo: 1 local e data · 2 cenário · 3 verbos · 4 o que há no local.*

Para agir, escolha um verbo e depois o objeto ou a pessoa:

- **EXAMINAR**: olhar com atenção um objeto, um lugar ou uma pessoa.

- **CONVERSAR**: falar com alguém.

- **PEGAR**: levar ou recolher algo.

- **USAR**: escolha primeiro um item que você carrega, depois onde usá-lo.

- **CONSULTAR**: ler documentos, fichas, livros e registros.

- **IR**: caminhar para uma saída visível no local, como uma trilha.

- **INVENTÁRIO**: ver e examinar os itens que você carrega.

- **MAPA**: viajar para os lugares já conhecidos na investigação.

- **CADERNO**: ler tudo o que você anotou.

O mapa só mostra os destinos abertos. Um lugar novo aparece quando alguém o menciona ou quando uma pista leva até ele. Quando a lista passa de 13 destinos, o painel mostra os mais recentes; a lista de baixo rola e tem todos.

## Fato, reconstituição e ficção

Cada informação do jogo vem marcada com uma etiqueta colorida, para você saber o que é histórico e o que é invenção.

| **Etiqueta** | **Cor**  | **Significado**                                                 |
|--------------|----------|-----------------------------------------------------------------|
| \[FATO\]     | verde    | Documentado, com fonte (jornais e revistas da época, inquérito) |
| \[DIVERG\]   | amarelo  | As fontes discordam; o jogo mostra as versões                   |
| \[RECONST\]  | azul     | Reconstituição plausível do que não ficou registrado            |
| \[FICÇÃO\]   | vermelho | Criado para a narrativa, a partir do conto                      |

Tudo o que importa vai para o **caderno de investigação**. Quando você descobre algo novo, aparece o aviso ANOTADO no alto da tela. O caderno guarda as anotações com as mesmas etiquetas; são 69 ao todo.

<img src="imagens/manual/06.png" alt="" width="340">

*Uma informação marcada como \[FATO\].*

O caderno é também a sua ferramenta no final: com ele você escolhe que manchete o jornal vai publicar.

<img src="imagens/manual/07.png" alt="" width="340">

*O caderno de investigação.*

## Salvar e carregar

O jogo salva no próprio disquete, num arquivo chamado SALVO.DAT. Há uma posição salva por disquete; cada novo salvamento substitui o anterior.

**Para salvar:** com a seleção na lista de verbos, aperte ESC (ou o botão B). No menu, escolha SALVAR O JOGO NO DISCO. A mensagem "Jogo salvo no disquete." confirma. Ficam guardados o local, as descobertas e todas as anotações do caderno.

**Para carregar:** na tela inicial, escolha CARREGAR JOGO SALVO.

<img src="imagens/manual/08.png" alt="" width="300">

*O menu aberto com ESC ou o botão B.*

| **Mensagem**                     | **O que fazer**                                                                |
|----------------------------------|--------------------------------------------------------------------------------|
| Não foi possível salvar          | Tire a proteção contra gravação do disquete ou verifique se ele não está cheio |
| Não há jogo salvo neste disquete | Ainda não há salvamento; comece um NOVO JOGO                                   |
| O jogo salvo é de outra versão   | O salvamento veio de uma versão anterior do jogo e não pode ser usado          |

Em emuladores, o salvamento fica dentro da imagem do disquete. No WebMSX, salve a imagem modificada (menu da unidade A) para não perder o jogo ao fechar o navegador.

## Os cinco capítulos

A investigação vai de 21 de agosto a 12 de setembro de 1966, entre Niterói, Campos dos Goytacazes e a praia de Atafona. Cada capítulo começa sozinho quando o anterior se completa.

<img src="imagens/manual/09.png" alt="" width="500">

*O Morro do Vintém visto da Rua Andrade Pinto.*

| **Capítulo**       | **Datas**     | **Do que trata**                                                                          |
|--------------------|---------------|-------------------------------------------------------------------------------------------|
| 1\. A remoção      | 21 a 23/08    | A subida ao Morro do Vintém, a identificação dos corpos, o laudo e os objetos apreendidos |
| 2\. O último dia   | 26 a 29/08    | Campos e Niterói: quem eram os dois técnicos e o que fizeram antes de subir o morro       |
| 3\. Vozes no ruído | 31/08 a 02/09 | Atafona, o radioamador e o que Miguel gravava à noite                                     |
| 4\. A receita      | 04 a 09/09    | Um professor, um médico, uma farmácia e o que sumiu do alto do morro                      |
| 5\. O outro lado   | 11 e 12/09    | A volta ao Vintém e a manchete que o jornal vai publicar                                  |

O jogo tem três finais, conforme a manchete escolhida. Todos terminam com o que se sabe de fato sobre o caso depois de 1966.

## Créditos

| **Função**                     | **Nome**                                                   |
|--------------------------------|------------------------------------------------------------|
| Criação, roteiro e direção     | Garrettimus                                                |
| Programação, cenários e textos | Garrettimus e I.A. (Claude, da Anthropic)                  |
| Música                         | Pedro Pimenta                                              |
| Inspiração                     | Cesar Chiozzo                                              |
| Explicação ficcional do caso   | Conto *O Caso das Máscaras de Chumbo*, de Davi M. Gonzales |
| Tocador de música PT3          | S.V. Bulba (Vortex Tracker II), Dioniso, SapphiRe e mvac7  |

Fontes históricas: revista O Cruzeiro (12/09/1966 e 04/05/1968) e o noticiário da imprensa de 1966 e 1967 sobre o inquérito, a exumação e o arquivamento do caso.

© 2026 Garrettimus.

## Roteiro de finalização

**Atenção: esta seção revela toda a solução.** Os passos abaixo levam ao final completo e coletam as 69 anotações. "MAPA \> X" significa abrir o mapa e viajar para X; "USAR A \> B" significa escolher o item A e depois o alvo B.

### Capítulo 1 — A remoção

<img src="imagens/manual/10.png" alt="" width="320">

*Delegacia de Niterói.*

1.  Rua Andrade Pinto: EXAMINAR \> trilha de terra. Depois IR \> trilha de terra.

2.  Alto do Morro: EXAMINAR \> corpos cobertos e EXAMINAR \> folhas de pindoba.

3.  USAR Câmera fotográfica \> folhas de pindoba.

4.  EXAMINAR \> Morro da Boa Vista. Depois CONVERSAR \> policial (ele conta a identificação).

5.  MAPA \> Redação: CONVERSAR \> Otávio e CONVERSAR \> Dirce (a leitora de Santa Rosa).

6.  MAPA \> IML de Niterói: CONVERSAR \> legista.

7.  MAPA \> Delegacia de Niterói: CONVERSAR \> delegado (ainda não recebe você).

8.  MAPA \> Santa Rosa – Dona Amélia: CONVERSAR \> Dona Amélia (ela mostra o desenho do disco).

9.  MAPA \> Delegacia: CONVERSAR \> delegado. CONSULTAR \> objetos apreendidos, EXAMINAR \> placas de chumbo, CONSULTAR \> bilhetes.

10. MAPA \> Redação: CONVERSAR \> Otávio. Ele manda você a Campos.

### Capítulo 2 — O último dia

<img src="imagens/manual/11.png" alt="" width="320">

*A oficina de Miguel, em Campos.*

1.  MAPA \> Campos – rodoviária: CONVERSAR \> guichê da Santo Antônio.

2.  MAPA \> Campos – oficina de Miguel: EXAMINAR \> bancada, EXAMINAR \> estante de livros, CONVERSAR \> amigo de Miguel.

3.  MAPA \> Campos – casa de Manoel: EXAMINAR \> balde no quintal, CONVERSAR \> vizinho no muro, CONVERSAR \> esposa de Manoel.

4.  MAPA \> Rodoviária de Niterói: CONVERSAR \> banca de jornais.

5.  MAPA \> Bar e Mercearia São Jorge: CONVERSAR \> atendente.

6.  MAPA \> Casa Brasília: CONVERSAR \> vendedora.

7.  MAPA \> Fluscop: CONVERSAR \> dono da loja.

8.  MAPA \> Rua Andrade Pinto: EXAMINAR \> trilha de terra.

9.  MAPA \> Campos – oficina de Miguel: CONVERSAR \> amigo de Miguel (ele fala de Atafona).

### Capítulo 3 — Vozes no ruído

<img src="imagens/manual/12.png" alt="" width="320">

*A praia de Atafona.*

1.  MAPA \> Praia de Atafona: EXAMINAR \> lugar da explosão. Depois CONVERSAR \> Nelson, o antenista.

2.  MAPA \> Casa do radioamador: CONVERSAR \> Brás e CONVERSAR \> jipe do Exército.

3.  MAPA \> Campos – oficina, à noite: CONVERSAR \> Osmar. Depois EXAMINAR \> gaveta da bancada (você recebe o gravador portátil e os rolos de fita).

4.  USAR Rolos de fita \> gravador de rolo.

5.  EXAMINAR \> caixa de válvulas (o envelope do exterior).

### Capítulo 4 — A receita

<img src="imagens/manual/13.png" alt="" width="320">

*A farmácia, em Campos.*

1.  MAPA \> Campos – Prof. Vidal: CONVERSAR \> Prof. Vidal.

2.  MAPA \> Niterói – Dr. Sampaio: CONVERSAR \> Dr. Sampaio (a carta traduzida).

3.  MAPA \> Campos – farmácia: CONVERSAR \> Teodoro. Depois CONSULTAR \> livro de receitas.

4.  MAPA \> Delegacia – 2º DP: CONVERSAR \> Investigador Paiva. EXAMINAR \> pilha de jornais.

5.  MAPA \> Santa Rosa – terreno baldio: USAR Câmera fotográfica \> garotos do campo. Depois EXAMINAR \> barraco de madeira (você recupera o Gerador de Pulsos).

### Capítulo 5 — O outro lado

<img src="imagens/manual/14.png" alt="" width="320">

*O alto do Vintém, à noite.*

1.  MAPA \> Campos – oficina, à noite: PEGAR \> caixa de válvulas (a válvula ECL82 nova).

2.  MAPA \> Vintém – à noite: IR \> trilha de terra.

3.  No alto: CONVERSAR \> lanternas na trilha.

4.  USAR Gerador de Pulsos \> marcas no capim.

5.  USAR Gravador portátil de Miguel \> marcas no capim.

6.  MAPA \> Redação – à noite. Escolha o final com USAR Caderno de anotações numa das manchetes.

### Os três finais

| **Manchete**     | **Final**                                                                                                                                       |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| A versão oficial | O jornal publica a explicação da polícia: técnicos morreram fazendo experiências                                                                |
| O disco voador   | O jornal estampa o disco voador no Vintém e a edição esgota                                                                                     |
| A sua reportagem | O final completo, em que você entrega tudo ao editor. Só é aceito se você tiver a carta traduzida (capítulo 4) e a gravação da voz (capítulo 5) |

Depois de qualquer final, o jogo mostra o epílogo com os fatos reais e a tela Em Memória, e volta à tela inicial. Salve antes de escolher a manchete para poder ver os três finais.

<img src="imagens/manual/15.png" alt="" width="320">

*O epílogo traz o que se sabe de fato sobre o caso.*

## Dicas

<img src="imagens/manual/16.png" alt="" width="400">

- **Converse duas vezes.** Muita gente só fala o que sabe depois que você descobre algo em outro lugar. Se alguém desconversar, volte mais tarde.

- **Leia o caderno quando travar.** As anotações mais recentes quase sempre apontam para o próximo lugar ou a próxima pessoa.

- **Olhe o mapa depois de cada conversa importante.** Um destino novo aparece sem aviso no cenário; o painel do mapa mostra os mais recentes primeiro.

- **CONSULTAR é diferente de EXAMINAR.** Fichas, bilhetes, livros e registros revelam mais quando consultados.

- **Use os itens.** A câmera serve para mais coisas além de fotografar a clareira, e cada item novo que aparece no inventário tem um lugar certo para ser usado.

- **Lugares voltam diferentes.** A oficina, a redação e o Vintém mudam à noite; vale a pena examinar tudo de novo.

- **Não há como morrer nem perder o jogo.** Experimente à vontade: uma ação errada só gera uma resposta curta.

- **Salve antes do final.** O capítulo 5 termina com uma escolha. Com um salvamento na Redação à noite, dá para ver os três finais.

- **Quer o final completo?** Você precisa ter lido a carta traduzida e ouvido o morro com o gravador de Miguel.

- **Repare nas etiquetas.** \[DIVERG\] mostra onde as fontes da época se contradizem, como o horário da subida ao morro: 14h ou 14h30.
