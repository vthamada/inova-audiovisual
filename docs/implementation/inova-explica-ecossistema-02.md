# Inova Explica 02 — A viagem de uma ideia: o que é um ecossistema de inovação

**Status:** conceito "A viagem de uma ideia" escolhido pelo usuário em 2026-11-22, no lugar da Vesperata. Roteiro v5 proposto, aguardando aprovação. Ainda não há narração, composição nem publicação.

- **Canal:** Instagram Reels, 1080 × 1920, 30 qps.
- **Duração-alvo:** ~55 s, até 60 s (limite de `config/channels/reel.yaml`).
- **Série:** segundo vídeo do Inova Explica, depois de [O que é uma startup?](inova-explica-startups-01.md).
- **Aprovador único:** o usuário.

## Definição que guia o vídeo

O usuário definiu em 2026-11-10: **"O Inova Diamantina é o Ecossistema de Inovação."** O Inova é o próprio ecossistema de Diamantina, não uma entidade de fora que coordena. Quem participa faz parte dele. A assinatura falada é "Inova Diamantina, Ecossistema de Inovação".

O conteúdo segue o carrossel de 8 cards já publicado pelo Inova (atores, o que a rede gera, Diamantina, "o futuro se constrói em rede") e o site oficial (https://inovadiamantina.com.br/, lido em 2026-11-10).

## Conceito: "A viagem de uma ideia"

Um único plano-sequência noturno por Diamantina. Uma ideia nasce numa janela, sozinha, como uma pequena luz. Ela atravessa a cidade e passa pela universidade, pelos empreendedores, pelo poder público e pela comunidade. A cada parada, ganha força e uma cor. No fim, a câmera sobe acima dos telhados e o rastro de luz deixado pela ideia desenha o diamante da logo, no gradiente azul→verde da marca.

**Por que este conceito (e não a Vesperata):**

- **Fiel à definição:** não há maestro nem coordenador. O diamante é feito do caminho da ideia por todos os atores; a rede é o Inova.
- **Concreto:** mostra o que um ecossistema faz, etapa por etapa, como uma história, no lugar de uma metáfora.
- **Cor como narrativa:** a luz ganha azul, azul-esverdeado e verde; o gradiente da marca nasce da história.
- **Cinematográfico:** Diamantina à noite, câmera contínua, subida sobre os telhados, diamante no céu.
- **Sem risco de associação:** não sugere que o Inova organize um evento real da cidade.

A Vesperata foi descartada em 2026-11-22: o maestro contradizia a definição (o público leria o Inova como regente), a mistura de músicos e atores confundia, e faltava o lado concreto.

## Roteiro v5 (proposta)

~90 palavras, com respiros. Cerca de 55 s.

| # | Narração | Na tela | Luz da ideia | Trilha |
|---|---|---|---|---|
| 1 | — | Abertura: logo e "Inova Explica" sobre a cidade escura | — | Silêncio, vento |
| 2 | Toda grande ideia começa pequena. E sozinha. | Janela acesa num casarão; uma jovem anota algo num caderno; uma luz pequena nasce sobre a página | Branca, fraca | Uma nota |
| 3 | Mas ela não cresce sozinha. | A luz sai pela janela e atravessa a rua; a câmera vai junto | Branca | A nota repete |
| 4 | Na universidade, ganha pesquisa. | A luz entra num laboratório de janelas altas; a pesquisadora ao microscópio | Azul | + segunda voz |
| 5 | Com quem empreende, vira solução. | Passa por uma sala com a equipe de uma startup | Azul-esverdeada | + baixo |
| 6 | O poder público abre caminho. | Cruza a fachada de um prédio público; a gestora à janela | Azul-esverdeada, mais forte | + pulso |
| 7 | E a comunidade testa, aprova e transforma. | Desce à rua: barracas, pessoas, a ideia passa de mão em mão | Verde | + percussão |
| 8 | Quando todo mundo se conecta, a ideia vira desenvolvimento. | A câmera sobe acima dos telhados; outras luzes acendem pela cidade e se cruzam | Todas as cores | A batida entra inteira |
| 9 | Isso é um ecossistema de inovação. | Vista de cima: o rastro da ideia desenha o diamante da logo sobre a cidade | Gradiente da marca | Ápice |
| 10 | Em Diamantina, ele tem nome: Inova Diamantina, Ecossistema de Inovação. Onde o passado encontra o futuro. | Logo com "Ecossistema de Inovação"; slogan | — | Acorde final |
| 11 | Faça parte. | "Faça parte" e o endereço do site | — | Ressoa e corta |

**Problema que a ideia resolve:** em aberto. O roteiro funciona genérico, mas um exemplo concreto e declaradamente ilustrativo deixaria a história mais clara. Opções: levar o artesanato local a mais turistas; reduzir o lixo das festas da cidade; ligar jovens a vagas de trabalho. A escolha muda o que a jovem anota, o que a startup constrói e o que a comunidade testa.

## Linguagem: animação 2D (decisão de 2026-11-23)

O usuário trocou o caminho realista e 3D por animação 2D. Os motivos: continuidade com a peça 01 e com o carrossel, controle total por código, personagens consistentes e menos produção.

- **A cidade começa apagada:** Diamantina em line art, com traço cinza-azulado sobre fundo navy escuro, desenhada por código no estilo do carrossel.
- **A ideia colore o caminho:** por onde a luz passa, o traço se acende e ganha cor (azul, azul-esverdeado, verde).
- **Desenho:** line art de gravura gerada pelo Codex, no traço do panorama de Diamantina já registrado. O desenho por código foi reprovado pelo usuário em 2026-11-23 (teste da pesquisadora). Personagens: J, R, E e G (pedido 005).
- **Final:** o rastro colorido forma o diamante sobre a cidade, no gradiente da marca.
- **3D:** Blender e three.js saem desta peça. A ADR-0011 continua valendo para peças futuras.

## Produção

| Camada | Como | Por quê |
|---|---|---|
| Cidade, cenas e personagens | Line art de gravura do Codex (pedido 005), no traço do panorama registrado, usada como máscara de traços | Qualidade de desenho com cara de Diamantina; tudo acende no mesmo sistema de luz |
| A luz que viaja, o rastro, as cores e o diamante | SVG com máscara e GSAP no HyperFrames | Trajetória e cor exatas, no tempo da voz |
| Câmera e profundidade | Camadas 2D com paralaxe | Movimento cinematográfico sem 3D |
| Texto palavra a palavra | HyperFrames, gramática da peça 01 | Continuidade da série |
| Trilha em camadas | Síntese por código, uma camada por ator | A música cresce com a ideia |
| Narração | ElevenLabs, mesma voz da peça 01, depois de conferir o plano da conta | Continuidade da série |

**Ordem:** teste da cidade acendendo → roteiro aprovado → fichas e poses do Codex → voz → composição → som → registro e `approval.json` → publicação pelo usuário.

## Cuidados

- **Pessoas:** todas fictícias, sem parecer com pessoa real; nunca apresentadas como integrantes do Inova.
- **Exemplo ilustrativo:** a legenda informa que a história e as cenas foram criadas com IA.
- **Lugar:** casarões no estilo colonial de Diamantina, sem afirmar que é uma rua ou um prédio específico.
- **Instituições e Pacto:** o vídeo fala só em papéis e não menciona o Pacto.

## Pendências

- Aprovação do roteiro v5 e escolha do problema.
- Logo com "Ecossistema de Inovação" (versão do carrossel) para registro.
- Card 04 do carrossel.
- Conferência do plano da conta ElevenLabs (ver testes).

## Testes feitos

### Rascunho completo para validação (2026-12-09)

O usuário pediu o vídeo inteiro para validar ("Prossiga para criar o vídeo todo para validarmos"). É um rascunho de estudo, fora do Git. Não é draft institucional nem final.

- **Roteiro:** v5 genérico, sem problema concreto escolhido. São 54 s: abertura com logo e "Inova Explica", 7 cenas desenhadas pela luz, diamante sobre a cidade, logo, slogan e "Faça parte" com o site.
- **Imagens:** cenas 005-03 (startup, SHA-256 `eac45d83…`), 005-04 (prédio público, `4917825d…`), 005-05 (comunidade, `cc4827cf…`) e 005-06 (cidade de cima, `7a9fcebb…`), geradas pelo Codex CLI com registro JSON. Elas se somam às 005-T1 a T3 e ao panorama. Nenhuma tem aprovação do usuário, e as fichas usadas como referência também não.
- **Narração:** OmniVoice local, voz desenhada "female, middle-aged, moderate pitch", semente 20261124, 12 falas geradas separadamente e posicionadas por tempo. Nenhum texto saiu da máquina. O texto aparece palavra a palavra, com os tempos estimados pelo tamanho das palavras dentro de cada fala (sem alinhamento forçado).
- **Trilha:** sintetizada por código, em camadas que entram com cada ator (nota, repetição, segunda voz, baixo, pulso, percussão, batida e acorde final), com ducking sob a voz. Mix em −13,3 LUFS, pico −1,3 dBFS.
- **Logo:** `brand.logo-horizontal-clara`, com hash conferido. "Ecossistema de Inovação" aparece só como texto da narração, no alto e separado do logo, conforme a restrição do registro.
- **Verificação:** lint e check do HyperFrames sem erros nem avisos, contraste AA nos 15 textos, snapshots conferidos, render de 1620 quadros (1080×1920, 30 fps) com áudio AAC.
- **Classe de evidência:** smoke test sintético. Nenhum material real foi usado.
- **Arquivos:** `C:\Users\vtham\inova-audiovisual-estudos\video02\`, com `inova-explica-02-rascunho.mp4` (SHA-256 `04d42dda17a4038716ea1f1e9a0ee5f94db2e99f9794eee2f0f82e32f7022262`), composição, scripts, voz, `legenda-rascunho.txt` e `SHA256SUMS.txt`.
- **Voz refeita (v2, 2026-12-09):** o usuário avaliou "A voz ficou ruim" e escolheu a ElevenLabs com a voz da peça 01.
  - **Geração:** serviço ElevenLabs, voz `m151rjrbWXbBqyq56tly` ("Carla - Institutional"), modelo `eleven_v4`, geração `300A9V3JWQsxLuX6O9hb`, 434 créditos.
  - **Envio:** só o texto do roteiro v5, sem dado pessoal, a pedido do usuário. Texto SHA-256 `e347b30e8459d1dafdb7c4b795bd5f1bbc0a25058770da668eb7e14b170daa23`, áudio (33,7 s) SHA-256 `ddda04866573a3b2881de911c6f1ae044e108eab9025a0699a95f97c99f84262`.
  - **Montagem:** o áudio foi cortado por fala com os tempos de palavra devolvidos pelo serviço. Com isso, o texto na tela passa a seguir a voz de verdade.
  - **Render:** `inova-explica-02-rascunho-v2.mp4`, SHA-256 `821a907eead875229008a81e7b28115569f06dfd45636b17fa3abe21e275e373`, mix em −12,0 LUFS.
  - **Pendência mantida:** a conferência do plano da conta segue aberta antes de qualquer publicação.
- **Pendente:** a validação do usuário. Seguem fechados: roteiro, imagens, voz, trilha, `DESIGN.md`, tipografia licenciada (a Segoe UI segue provisória), registro dos assets e `approval.json`.

### Teste 2D: a luz desenha a viagem da ideia (2026-12-07)

Plano-sequência de 10 s, sem texto e sem áudio. Uma faísca de luz desenha o quarto de J, que ergue a cabeça. A câmera entra pela janela, voa sobre o panorama dos telhados, entra pela janela em arco e chega ao microscópio de R. Termina num clarão.

- Imagens: 005-T1-quarto, 005-T2-quarto-ergue (só a cabeça, composta sobre T1) e 005-T3-laboratorio, geradas pelo Codex CLI, mais o panorama de traço já existente. São todas imagens de IA com registro JSON, ainda sem aprovação do usuário.
- Técnica: um mapa de tempo por pixel (Dijkstra sobre a tinta, guiado pelo caminho da faísca) controla a revelação do traço. O traço "ferve" a 12 quadros por segundo, com seis deslocamentos de semente fixa.
- Arquitetura: a camada de traço de cada palco é pré-renderizada em vídeo por Python e FFmpeg. HyperFrames faz câmera, faísca, transições e clarão, com `mix-blend-mode: screen`. A primeira versão, só com filtros SVG, levava cerca de 30 s por quadro e foi trocada.
- Verificação: lint e check do HyperFrames sem erros, snapshots e render de 300 quadros (1080×1920, 30 fps) em cerca de 73 s.
- Classe de evidência: smoke test sintético. Nenhum material real foi usado.
- Arquivos fora do Git: `C:\Users\vtham\inova-audiovisual-estudos\viagem-ideia-2d\`, com `teste-viagem-10s.mp4`, scripts e `SHA256SUMS.txt`.
- Decisão do usuário (2026-12-07): "Sim, adotar". O plano-sequência em que a luz desenha a cena passa a ser a direção de animação do vídeo 02. A decisão não aprova as imagens 005-T, o roteiro nem os assets. Cada um segue no seu gate.
- Melhorias já vistas: gerar as imagens dos pontos de zoom em resolução maior e acender a faísca já no primeiro quadro.

### Teste 2D: a ideia acende o panorama (2026-11-23)

- **Contexto:** o usuário reprovou a pesquisadora desenhada por código ("Ficou bom não"). Para separar técnica de desenho, o mesmo efeito de luz foi aplicado sobre a line art do panorama já registrado (`illus.panorama-diamantina-v2`, SHA-256 `efa7a5bf…`).
- **Técnica:** a imagem vira uma máscara de linhas (luminância invertida, FFmpeg). Por baixo, os traços ficam apagados em azul acinzentado. Por onde a luz passa, uma máscara suave revela os mesmos traços no gradiente da marca, com brilho. Não há alteração no desenho da imagem.
- **Verificação:** `check` aprovado; render de 150 quadros.
- **Avaliação:**
  - **Conclusão:** a técnica é boa; o desenho por código é que estava fraco.
  - **Resultado:** a line art de qualidade, com cara de Diamantina, acesa pela ideia, chega ao nível desejado.
  - **A corrigir:** a borda de baixo da imagem aparece cortada e precisa de esfumado.
- **Arquivos:** `teste-panorama.mp4` e `gen-pano.mjs`, em `C:\Users\vtham\inova-audiovisual-estudos\viagem-ideia-2d\`.

### Teste 2D: a pesquisadora em line art (2026-11-23)

- **O que é:** 5 s, tudo em código, sem imagem gerada. Mostra o laboratório (janela em arco, bancada, microscópio e frascos) e a pesquisadora de perfil. A luz entra pela janela e chega à lâmina; a cena acende em azul por uma máscara radial; ela ergue a cabeça e a luz segue viagem. O texto "Na universidade, ganha pesquisa." entra palavra a palavra, com "pesquisa" em gradiente.
- **Verificação:** `check` aprovado depois de mover a vinheta para baixo do texto; contraste AA nos 11 textos; render de 150 quadros.
- **Avaliação:**
  - **Funcionou:** a figura se lê como pesquisadora no microscópio, e acender a pessoa junto com o cenário unifica o sistema de luz.
  - **A melhorar:** a figura está rígida e simples. No começo, o tubo do microscópio cobre o rosto dela. O braço tem forma pouco natural.
  - **Caminho:** desenhar cada personagem com mais pontos de pose e partes separadas (cabeça, tronco, braços), para animar gestos.
- **Arquivos:** `teste-pesquisadora.mp4` e `gen-pesq.mjs`, em `C:\Users\vtham\inova-audiovisual-estudos\viagem-ideia-2d\`.

### Teste 2D: a ideia acende a cidade (2026-11-23)

- **O que é:** 5 s em HyperFrames 0.7.82. A cidade em line art é gerada por código, com semente fixa: três fileiras de casarões, morro, igreja de duas torres e estrelas. A luz nasce numa janela e percorre uma trilha até a igreja. Uma máscara suave revela, por onde a luz passa, uma cópia do traço no gradiente da marca e as janelas acesas em âmbar. A câmera acompanha a luz.
- **Verificação:** lint com 0 erros e 1 aviso (arquivo grande, porque a cidade está embutida), validate sem erros de console, inspect com 0 problemas de layout, render de 150 quadros em ~33 s.
- **Avaliação:**
  - **Funcionou:** a ideia "a cidade ganha vida por onde a ideia passa" se lê com clareza.
  - **Céu livre:** a metade de cima do quadro sobra para o texto da narração.
  - **A melhorar:** os casarões são repetitivos e genéricos. Falta a cara de Diamantina (sacadas mais marcadas, telhados, serra ao fundo), e o traço da cidade apagada está fraco demais.
- **Arquivos:** `C:\Users\vtham\inova-audiovisual-estudos\viagem-ideia-2d\`; `teste-cidade.mp4`, SHA-256 `6c592126…`.

### Imagem por IA na ElevenLabs (2026-11-10)

- **Vídeo com IA:** indisponível; a ElevenLabs recusou a geração de vídeo no plano atual. Nenhum crédito gasto.
- **Quadro de teste:** `rua-noite.png` (1152 × 2048, SHA-256 `86554594ad24fd09a90ecf2f07f520b0d9e3bcba4b261e651e944c1447151233`), `gpt-image-2.5-sunburst`, flow `No88qNcLQq1JVERhvg1N`, 275 créditos. Luz, atmosfera e casario em nível cinematográfico; 2K perde nitidez nas aproximações.
- **Quadros extras:** `004-02-pesquisadora.png` (SHA-256 `ca384424…`) e `004-03-estudantes.png` (SHA-256 `a1c4a049…`), 518 créditos cada. Os demais foram recusados pelo limite diário do **plano gratuito**.
- **Decisão do usuário:** todas as imagens da peça vêm do Codex. Os quadros da ElevenLabs ficam só como teste.
- **Plano da conta:** a resposta `free_tier_image_limit_reached` indica plano gratuito, o que contradiz a declaração de plano pago da emenda de 2026-11-06 da ADR-0009. O usuário precisa conferir antes de publicar a narração da peça 01.
- **Arquivos:** `C:\Users\vtham\inova-audiovisual-estudos\vesperata-teste\`.

### Projeção de câmera no Blender (2026-11-22)

- **Montagem:** o quadro de teste foi projetado no Blender 5.2.2 sobre geometria simples (chão em aclive, fachadas, céu, fundo), render Workbench só com textura.
- **Resultado:** o quadro 1 reproduz a imagem; em 4 s a câmera avança 5,5 m e sobe 1,1 m, com paralaxe real. 120 quadros em ~1,5 min na RTX 3050.
- **Limites:** elementos salientes (sacadas, pessoas) precisam de geometria própria; aproximações fortes esticam a textura, então os quadros finais pedem 4K.
- **Arquivos:** `C:\Users\vtham\inova-audiovisual-estudos\vesperata-blender\` (`projecao.py` SHA-256 `44d313a3…`, `prova-projecao.mp4` SHA-256 `51a7fd33…`).

### Fotos reais da Vesperata (2026-11-10)

Enviadas pelo usuário só como referência de clima. Não vão a nenhum gerador, porque mostram pessoas reais e marcas de terceiros. Com a troca de conceito, ficam apenas como referência de luz noturna e casario.

## Limites deste documento

É planejamento. A compreensão do público só se mede com teste.
