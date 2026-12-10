# Briefing — Inova Explica: o que é uma startup?

**Para:** ilustração/motion, gestão da marca, responsável pelo conteúdo e pessoas de referência em patrimônio local.
**Status:** em validação. Nada aqui está aprovado para composição institucional, render final ou publicação. Desde 2026-11-05, o usuário é o aprovador único deste vídeo. As perguntas abaixo orientam a revisão dele, e consultas a outras áreas são opcionais.
**Plano técnico:** [inova-explica-startups-01.md](inova-explica-startups-01.md).

## O que estamos fazendo

Um Reel de até 60 s para explicar a pessoas de Diamantina e região, sem familiaridade com o tema, o que é uma startup e por que o ecossistema importa.

## Conceito: "Toda ideia começa bruta"

Uma startup lapida uma ideia como se lapida uma pedra. Cada teste é um corte que revela uma nova face. Mas nenhum diamante brilha sem luz, e essa luz vem do ecossistema. No fim, a conexão chega à cidade e a marca assina.

**O que deve ficar na memória:** startup testa um jeito novo de resolver um problema, e ninguém faz isso sozinho.

## Referência de movimento

Estudo interno `estudo10-som.mp4`, 60 s, narrado, com trilha provisória e efeitos. SHA-256: `4f913371d6f9c6b0a89dbcc0020ae41909328392f684ab2d7e6003568bb04848`. Substitui o `estudo6.mp4` como referência.

- **Serve para avaliar:** história, ordem, ritmo, sincronia de voz e texto, linguagem visual e clareza.
- **Não serve para avaliar:** tipografia final, trilha final ou fidelidade da cidade.
- **Não é asset:** não publicar nem usar como peça ou base de render. As formas, fontes e o desenho da cidade são provisórios.
- **Compartilhamento:** o arquivo não fica no Git, e deve ser enviado por canal privado definido pela equipe.

## Storyboard

Roteiro v3, com os tempos da narração do Estudo 10. A história é contada por quatro personagens fictícios: a produtora e o comprador têm o problema, e uma equipe de duas pessoas é a startup que cria e testa a solução.

| Tempo | Narração | Imagem |
|---|---|---|
| 0–2,5 s | Afinal, o que é uma startup? | Logo e "Inova Explica" na abertura; a pedra bruta cai na tela clara |
| 2,5–9,4 s | É um negócio novo que testa uma solução inovadora para um problema real, sem saber ainda se vai dar certo. | Broto, lâmpada e moeda girando sem decidir o lado |
| 9,4–14 s | Imagine que produtores da região têm dificuldade para vender o que produzem. | A produtora preocupada e o comprador procurando; selo "exemplo ilustrativo" |
| 14–22 s | Uma loja comum atende quem chega até ela. Uma startup testa outro caminho: conectar produtores e compradores. | Mercearia recebendo clientes; a equipe com a ideia; o celular ligando os dois lados |
| 22–31,5 s | Ela lança uma versão simples, ouve quem usa, corrige e testa de novo. É como lapidar: cada teste revela uma nova face. | A equipe entrega, a produtora reclama, a equipe corrige e os dois testam; a pedra ganha um corte a cada passo e vira diamante |
| 31,5–37,7 s | Se der certo, atende muito mais gente sem que o custo cresça junto. Isso é escalar. | O mesmo celular ligado a 16 pessoas |
| 37,7–39,9 s | Mas ela não faz isso sozinha. | O fundo escurece em íris; a equipe travada, de costas |
| 39,9–48 s | Universidades pesquisam, governo cria condições, ambientes de inovação conectam, empresas testam e compram. | Microscópio, prédio público, quebra-cabeça e aperto de mãos mandam feixes até a equipe |
| 48–54,9 s | Em Diamantina, startups podem transformar ideias daqui em soluções, empregos e oportunidades. | A produtora vende e o comprador leva a sacola cheia; uma mão planta uma muda |
| 54,9–60 s | Diamantina: onde o passado encontra o futuro. | O panorama de Diamantina se revela, o slogan é escrito enquanto é dito, e entra o logo |

## Para ilustração e motion

### 1. Pedra e diamante

- **Três estados que se transformam:** bruta, em corte e lapidada, com faces separáveis e cortes animáveis.
- **Linguagem:** plana, geométrica e sóbria, sem joia 3D, brilho de luxo, neon ou aparência gamer.
- **Diferença do logo:** a forma deve conversar com a marca, sem copiar, completar ou substituir o símbolo.
- **Sem personagem:** não é mascote, e não recebe rosto.

### 2. Line art de fechamento

- **Tema:** uma paisagem que remeta a Diamantina. O usuário escolheu o panorama v2 gerado por IA (igreja, palmeiras, casario e morros).
- **Fidelidade:** confirmada por quem conhece a cidade, sem inventar elementos.
- **Formato:** o panorama é imagem sem camadas. Um vetor em camadas só é necessário se o fechamento voltar a ser desenhado traço a traço.
- **Vertical:** composição pensada para 9:16, com legibilidade no celular.
- **Origem:** desenho próprio ou criado com IA, nos limites da [ADR-0010](../decisions/ADR-0010-ilustracao-com-ia.md). Referências públicas servem para entender a forma, mas não para decalque. Sem vetorização automática ou recriação da logo.
- **Imagem escolhida:** panorama v2, 1897 × 829 px, SHA-256 `efa7a5bfd991a8452ac4e90cca305d6bd5493a535c4e4a74b13bb959f2732a77`. Não está aprovado nem registrado. É outro desenho, não uma ampliação do v1, e a conferência de fidelidade vale para ele. O panorama v1 e a line art `passadico-serra-v2.svg` ficam como alternativas.
- **Vertical e animação:** por ser horizontal e sem camadas, entra com movimento lateral lento e revelação por máscara, com o slogan escrito à mão. No vertical, o v2 é ampliado 20% e a base cortada se dissolve por máscara. Estudo 6 testado tecnicamente; o efeito em movimento depende de avaliação no celular.

### 3. Sistema visual

- **Base:** o visual da série Inova Explica. Branco gelo e azul-marinho, com azul, turquesa e verde em acentos.
- **Texto:** a fala aparece palavra a palavra, no tempo da voz. A palavra-chave fica grande e em gradiente, e o apoio, em 68 px, sem legenda separada. O texto fica a 110 px da imagem, e o bloco ocupa a faixa livre do Reels, entre ~220 e ~1500 px.
- **Assinatura:** logo e "Inova Explica" juntos só na abertura; logo completo no fechamento.
- **Movimento:** câmera em movimento contínuo, cenas que entram desfocadas e saem passando pela câmera, planos de 1 a 3 s e troca para o escuro na virada. A gramática vem da desmontagem das referências, mas o visual delas não foi adotado.
- **Tipografia:** título forte e apoio simples. A Segoe UI Black é provisória.

### 4. Personagens e ilustrações

- **Estilo:** ilustração vetorial plana e geométrica, com facetas separadas por fio branco gelo, da mesma família da pedra.
- **Personagens fixos e fictícios:** a produtora, de lenço turquesa e avental verde; o comprador, de camiseta navy; e a equipe, uma fundadora de óculos e um fundador de mochila. Todos adultos, com rosto simplificado.
- **Origem:** pedido 003 ao Codex, pela emenda 2 da ADR-0010. As imagens não podem mostrar pessoa real ou menores, nem simular um registro de evento do Inova.
- **Situação:** 25 imagens candidatas, com prompt, data e hash registrados. A ferramenta não informa o modelo.

### Referências públicas, só para estudo

Licenças não conferidas e imagens não analisadas nesta etapa. Abrir a página de cada arquivo antes de qualquer uso.

- [Categoria do centro histórico no Wikimedia Commons](https://commons.wikimedia.org/wiki/Category:Historic_Town_of_Diamantina)
- [Categoria Casa da Glória](https://commons.wikimedia.org/wiki/Category:Casa_da_Glória_(Diamantina))
- [Início do dia no Passadiço da Glória](https://commons.wikimedia.org/wiki/File:Início_do_dia_no_Passadiço_da_Glória.jpg)
- [Cruzeiro da Luz com Serra do Espinhaço](https://commons.wikimedia.org/wiki/File:Cruzeiro_da_Luz_com_Serra_do_Espinhaço_Diamantina.jpg)
- [Passadiço da Glória no Google Arts & Culture](https://artsandculture.google.com/asset/passadiço-da-glória-historic-centre-of-the-town-of-diamantina/tAHYy_o-rxPcWA?hl=en), com direitos indicados para a Embratur

## Entregas e direitos

| Entrega | Situação | Formato | Exige |
|---|---|---|---|
| Logo horizontal | Logo novo registrado em 2026-11-06, em três versões (claro, escuro e menor) | PNG; vetor desejável | Decidir se a assinatura "Ecossistema de Inovação" continua obrigatória |
| Ilustrações de personagens e objetos | 25 candidatas do pedido 003 ao Codex | PNG 2048 px com transparência | Aceitar o registro sem nome do modelo, aprovação do usuário nesta peça, identificação de IA e registro |
| Símbolo e versões | Pendente | SVG | Fornecimento pela marca, se for usado |
| Família tipográfica | Pendente | Arquivos e pesos | Licença para vídeo |
| Pedra e diamante | A criar | Vetor em camadas | Cessão de direitos e aprovação do usuário nesta peça |
| Line art de fechamento | Panorama v2 escolhido, não aprovado | WebP 1897 × 829 px; versão maior e com mais espaço embaixo desejável | Validação de fidelidade, aprovação do usuário nesta peça, identificação de IA e registro (ADR-0010) |
| Rede, nós e eventuais ondas | A criar ou fornecer | Vetor | Origem, licença e aprovação |
| Safe area 9:16 e tokens de motion | Pendente | Medidas documentadas | Aprovação sobre hero frames |
| Trilha e efeitos | Trilha local provisória; efeitos sintetizados por código | Áudio | Trilha licenciada para Instagram |
| Narração | v3 gerada em 2026-11-06, com sincronia aprovada pelo usuário | MP3 63,0 s; editada para 58,8 s | Plano, treinamento desligado, condições da voz e revisão factual |

Todo arquivo aprovado deve informar: autor, origem, licença ou cessão, titular, canais, crédito, restrições, aprovador e data, para registro em `assets/registry.yaml`.

## Perguntas para validação

### Gestão da marca

1. A metáfora da lapidação é adequada à marca?
2. Uma pedra lapidada ao lado do símbolo do logo reforça ou compete com ele?
3. O diamante e a rede podem usar a mesma família visual do logo?
4. Qual é o logo oficial para o fechamento, e qual variante vale para o vídeo?
5. Quem é o responsável institucional pela aprovação visual?

### Patrimônio e comunidade

1. O diamante como metáfora é aceitável, dada a história de garimpo, exploração e escravidão?
2. O que deve ser evitado na fala e na imagem?

Decisão do usuário em 2026-11-05: a imagem final só precisa ser uma paisagem que remeta a Diamantina. O sentido simbólico e a história do Passadiço da Glória não serão investigados nem bloqueiam a peça. A conferência da fidelidade do desenho continua valendo.

### Responsável pelo conteúdo

1. A definição e o trecho "sem saber ainda se vai dar certo" estão corretos para o público?
2. O exemplo fictício dos produtores funciona, ou há exemplo melhor?
3. A comparação com a loja evita sugerir que um modelo é melhor que o outro?
4. Os papéis de universidades, governo, ambientes de inovação e empresas estão corretos?
5. "Em Diamantina, startups podem transformar ideias daqui em soluções, empregos e oportunidades" está adequado como possibilidade, sem promessa?
6. A legenda legal sobre a LC 182/2021 segue válida? Alterações posteriores não foram verificadas.
7. Qual é o CTA e o destino?
8. Qual é o texto de identificação da voz sintética?

## Teste de compreensão

Recomendado, sem bloquear a publicação. Usar o estudo sem publicar, com a narração lida em voz alta ou com as legendas, e registrar essa condição.

- **Quem:** 5 pessoas do público que não conhecem o tema.
- **Como:** assistir uma vez, sem explicação prévia, e responder individualmente.
- **Dados:** registrar respostas sem nome. Autorização necessária se houver gravação.

**Perguntas:**

1. Com suas palavras, o que é uma startup?
2. Qual a diferença para um negócio comum?
3. Por que ela não faz isso sozinha?
4. O que significa "escalar"?
5. O que a pedra representa? Algo pareceu estranho ou confuso?
6. De qual momento você mais lembra?

**Critério sugerido:** pelo menos 4 de 5 pessoas acertam, em essência, as perguntas 1 a 3. Se não, o usuário decide se revisa o roteiro.

## Ordem de trabalho

1. O usuário revisa fatos e roteiro.
2. O usuário define trilha, tipografia, logo e estilo de legenda.
3. Áudio aprovado, dentro do limite de 60 s.
4. Ilustração final e registro dos assets.
5. Composição, draft e aprovação única do usuário.
6. Publicação por ação humana.

## Limites

- Este briefing não abre o `DESIGN.md` para outras peças e não aprova nenhum asset por si só.
- Não usar referências, frames dos estudos ou imagens de terceiros como assets finais.
- Os fatos históricos vieram de fontes públicas não oficiais e precisam de confirmação.
