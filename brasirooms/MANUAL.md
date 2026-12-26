<img src="imagens/manual/01.png" alt="Tela de abertura" width="500">

*Tela de abertura*

# Brasirooms

*São Paulo, 1986*

Adventure de horror em 5 capítulos para MSX2 - Manual

Garrettimus - 2026

## A história

Agosto de 1986. No centro de São Paulo, os moradores do **Edifício Copan** acabam de assumir a administração do prédio, e a nova administração contratou vigias. Você é **David**, vigia da noite, turno da meia-noite às seis.

Há três noites, alguma coisa zumbe no subsolo. Um zumbido de lâmpada fluorescente, só que mais grave, numa casa de máquinas onde nenhuma lâmpada está ligada. A parede do fundo está úmida e morna, e por uma fresta passa uma luz amarela.

Você chama o vizinho do 17º andar, o **Prof. Romero**, físico recém-chegado de uma temporada na Universidade Miskatonic. Atrás da parede há uma sala esquecida e, no chão, uma caixa de papelão amarelo cheia de **fitas VHS**, gravadas entre 1983 e 1987 por um homem chamado **Ivan**. Uma delas tem data de fevereiro de 1987. E ainda é agosto de 1986.

O jogo é ficção. A empresa das fitas, a equipe e o poço sob o Copan não existiram. O Copan, o Programa Nuclear Paralelo, o Castelinho da Rua Apa e a origem da foto que deu início ao mito dos Backrooms são fatos, contados nas fichas, com fontes.

## O que você precisa

- Um MSX2 com 64 KB de RAM e drive de disquete, real ou emulado.
- O arquivo **brasirooms.dsk**, uma imagem de disquete de 720 KB.

O disquete inicia sozinho pelo Disk BASIC: o arquivo AUTOEXEC.BAS carrega o jogo. Depois de uma barra de carregamento vem a tela de abertura, com o som de uma fita rodando no videocassete.

### No WebMSX

Abra o WebMSX no navegador, escolha uma máquina MSX2 e arraste o arquivo .dsk para a tela (ou use o ícone do drive A). A máquina reinicia e o jogo carrega.

### No openMSX

Use uma máquina MSX2 com drive e o disquete no drive A, por exemplo: `openmsx -machine <MSX2 com drive> -diska brasirooms.dsk`.

### Numa máquina real

Grave a imagem num disquete de 720 KB (2DD) e ligue o computador com ele no drive. Se aparecer "Pouca memoria", religue segurando a tecla CTRL: isso desliga o segundo drive e libera memória.

## Controles

- **Setas** ou **joystick**: escolhem verbos e itens das listas.
- **Direita**, **ESPAÇO** ou **botão A**: confirmam e passam as páginas das mensagens.
- **Esquerda**: volta da lista de itens para a lista de verbos.
- **ESC** ou **botão B**, na lista de verbos: abre o menu para salvar o jogo.

## A tela de jogo

<img src="imagens/manual/02.png" alt="O apartamento do Prof. Romero" width="450">

*O apartamento do Prof. Romero: cenário, verbos à esquerda, "AQUI HÁ" à direita*

No alto ficam o **local** e a **data**. Quando você faz uma anotação nova, aparece o aviso ANOTADO, com um som curto. No meio fica o cenário. Embaixo, à esquerda, a lista de **verbos**; à direita, a lista do que existe naquele lugar. Ao escolher um item, uma seta aponta para ele no cenário.

O Prof. Romero acompanha você em boa parte do jogo. Ele não aparece nos cenários (o jogo só mostra lugares e objetos), mas está na lista "AQUI HÁ", e vale conversar com ele sempre que você não souber o que fazer.

### Os verbos

- **EXAMINAR**: olhar de perto. É o verbo que mais revela.
- **CONVERSAR**: falar com o Prof. Romero.
- **PEGAR**: levar um objeto para o inventário.
- **USAR**: escolha um objeto do inventário e depois onde usá-lo. É assim que as fitas vão para o videocassete.
- **CONSULTAR**: ler livros, jornais e plantas. Muitas vezes abre uma ficha.
- **IR**: lista as saídas do lugar.
- **INVENTÁRIO**: mostra o que você carrega. Escolher um item o examina.
- **MAPA**: lista os lugares abertos e leva até eles.
- **CADERNO**: todas as anotações da investigação, na ordem em que foram feitas.

<img src="imagens/manual/03.png" alt="O caderno de anotações" width="450">

*O caderno de anotações*

## As fitas

As fitas VHS são o coração do jogo. Quando uma fita entra no aparelho, a tela vira a de um videocassete dos anos 80: o azul com PLAY, a imagem que entra rolando até firmar, as faixas de chiado que sobem pela tela, a data carimbada no canto, a luz fluorescente piscando. A voz do Ivan aparece em legenda.

<img src="imagens/manual/04.png" alt="Uma das fitas" width="450">

*Uma das fitas, gravada em março de 1985*

Preste atenção no que as fitas dizem e mostram: algumas falas são instruções que você vai precisar mais tarde. Cada fita toca uma vez só; o que importa fica no caderno.

## Dois mundos

O Copan de 1986 aparece em tons de cinza. Do outro lado do poço, tudo é amarelo: papel de parede, carpete úmido, luminárias zumbindo. Lá, até a interface do jogo amarela.

<img src="imagens/manual/05.png" alt="O corredor amarelo" width="450">

*O corredor amarelo*

## As etiquetas

<img src="imagens/manual/06.png" alt="Uma informação marcada como ficção" width="450">

*Cada informação vem marcada com a sua origem*

Como nos outros adventures da série, cada informação aparece marcada:

- **[FATO]**, em verde: documentado, com fonte.
- **[DIVERG]**, em amarelo: as versões divergem.
- **[RECONST]**, em azul: reconstituição de um lugar ou de uma cena.
- **[FICÇÃO]**, em vermelho: criado para a narrativa.

As **fichas** reúnem os fatos de cada assunto, com as fontes no fim: o Programa Paralelo, o Edifício Copan, as fitas VHS, a foto dos Backrooms e o Castelinho da Rua Apa. Elas aparecem ao examinar ou consultar certos objetos.

<img src="imagens/manual/07.png" alt="O crachá da Atalaia Sondagens" width="450">

*O crachá da Atalaia Sondagens, empresa fictícia*

## Salvar e carregar

Na lista de verbos, aperte **ESC** (ou o botão B) e escolha **SALVAR O JOGO NO DISCO**. O jogo grava o arquivo SALVO.DAT no próprio disquete, que por isso não pode estar protegido contra gravação. Na tela de abertura, **CARREGAR JOGO SALVO** retoma do ponto salvo.

## As regras desta ficção

- A Atalaia Sondagens, a equipe das fitas, o poço sob o Copan e os personagens são inventados.
- Pessoas reais citadas nas fichas aparecem só com o que está documentado, e nenhuma fala é atribuída a elas.
- As vítimas do crime do Castelinho, em 1937, aparecem com seus nomes reais, com respeito.
- Os cenários mostram lugares e objetos. Nunca pessoas.

## Créditos

**Roteiro, motor e cenários:** Garrettimus e I.A.

**Agradecimentos** a Kane Parsons e a todos que contribuem com o lore dos Backrooms, da foto de 2002 e do post anônimo de 2019 em diante.

**Prof. Romero:** "The Transition of Juan Romero" (1919), de H. P. Lovecraft. **David:** um amigo do autor.

**Fontes das fichas:** Gazeta do Povo, Congresso em Foco, Diário do Comércio (Acervo Nacional), Assembleia Legislativa de SP, Gazeta SP, Internet Archive, Wikipedia, PBS Wisconsin, PetaPixel, Atlas Obscura, Metrópoles, The Line Up.

Em memória de Maria Cândida, Álvaro e Armando Guimarães dos Reis.

(c) 2026 Garrettimus.
