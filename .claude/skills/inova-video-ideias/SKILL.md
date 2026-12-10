---
name: inova-video-ideias
description: Usar quando for propor, escolher ou roteirizar um vídeo do Inova Diamantina e faltar ideia, formato, gancho ou estilo visual. Também quando o usuário pedir "ideias de vídeo", "pauta", "série", "outro formato", "roteiro" ou "qual animação usar". Traz o catálogo de formatos, técnicas visuais, ganchos e regras de roteiro já testadas no projeto.
---

# Ideias e formatos de vídeo do Inova

Use este catálogo para propor de 2 a 4 caminhos ao usuário, com uma recomendação. Quem escolhe é ele. Toda ideia passa pelos limites do fim desta skill antes de virar roteiro.

## Formatos

| Formato | Para quê | Estrutura | Duração | Precisa de mídia real? |
|---------|----------|-----------|---------|------------------------|
| **Inova Explica** | explicar um conceito (startup, incubadora, ecossistema, edital, propriedade intelectual) | gancho, problema, explicação em 3 passos, "em Diamantina…", chamada | 45–60 s | não |
| **A viagem de uma ideia** | mostrar atores do ecossistema em sequência | uma ideia (luz) passa de cena em cena: quarto, universidade, startup, poder público, comunidade, cidade | 50–60 s | não |
| **Palavra da semana** | glossário de inovação | palavra grande, definição em uma frase, exemplo, chamada | 15–25 s | não |
| **Mito ou verdade** | desfazer um engano comum ("startup é só app") | afirmação, carimbo mito/verdade, explicação, fecho | 20–35 s | não |
| **Passo a passo** | como participar, se inscrever ou usar o portal | 3 a 5 passos numerados, cada um com um ícone animado | 30–45 s | não; telas do portal só com o site real autorizado |
| **Perguntas frequentes** | responder uma dúvida que chega ao Inova | pergunta na tela, resposta curta, onde saber mais | 20–40 s | não |
| **Convite de evento** | divulgar evento, edital ou chamada | data, lugar, para quem, como se inscrever | 15–30 s | não; dados conferidos pelo usuário |
| **Mapa do ecossistema** | mostrar quem faz parte | nós e linhas que se acendem, um ator por vez, fechando no diamante | 30–50 s | não; nomes de parceiros só com autorização |
| **Linha do tempo** | contar uma trajetória | marcos em sequência numa linha que se desenha | 30–60 s | só datas e fatos confirmados pelo usuário |
| **Um dia de…** (ficção rotulada) | mostrar uma profissão ou papel no ecossistema | personagem fictício atravessa o dia em 4 a 6 cenas | 30–60 s | não; legenda diz que é ficção |
| **Bastidores e recap** | registrar evento real | cortes do material, lower thirds, números reais | 30–90 s | **sim**: ingestão e autorização (`/inova-ingest-and-probe`, `/inova-editorial-edit-plan`) |
| **Depoimento** | voz de quem participa | fala real cortada, legenda, nome e papel | 30–60 s | **sim**: autorização de imagem e voz por escrito |
| **Teaser de série** | anunciar uma série nova | 3 imagens rápidas, título, "em breve" | 8–15 s | não |

## Técnicas visuais

| Técnica | Quando usar | Como fazer |
|---------|-------------|------------|
| **A luz desenha a cena** (estilo adotado no vídeo 02) | narrativa em cenas, tom poético | line art do Codex e traço revelado por uma faísca: `/inova-video-luz-desenha` |
| **Tipografia cinética** | glossário, mito ou verdade, frases fortes | palavras entram no tempo da voz, palavra-chave em gradiente da marca |
| **Diagrama vivo** | mapa do ecossistema, passo a passo | SVG com `pathLength=1` e animação de `stroke-dashoffset` em GSAP; nós aparecem em sequência |
| **Mergulho de câmera** | ligar cenas | zoom num ponto da cena (janela, tela, porta) que vira a cena seguinte |
| **Ilustração com parallax** | cenas estáticas com profundidade | 2 a 4 camadas PNG em velocidades diferentes |
| **Recorte de papel / colagem** | tom leve, didático | imagens do Codex com contorno branco e sombra, entrando com pequeno giro |
| **3D leve** | objetos-símbolo (diamante, lâmpada, engrenagem) | ver ADR-0011 e `/inova-mg-styles-reference`; sempre pré-renderizado |
| **Pixel / glitch** | tema tecnologia, transições curtas | `/inova-pixelfx`, sem abusar |

Combine no máximo duas técnicas por peça: uma de base e uma de destaque.

## Ganchos (primeiros 2 segundos)

- Pergunta direta: "Você sabe o que é uma startup?"
- Contradição: "Toda grande ideia começa pequena. E sozinha."
- Número confirmado pelo usuário.
- Imagem que se desenha sozinha, antes de qualquer texto.
- Palavra única enorme na tela.

## Regras de roteiro

- Numere as falas: 01, 02… Uma ideia por fala, de 1 a 4 segundos.
- Escreva para o ouvido, em frases curtas na ordem direta. A narração lê exatamente esse texto.
- Marque palavras-chave para destaque visual (no máximo uma ou duas por fala).
- Feche com a marca e a chamada: "Inova Diamantina, Ecossistema de Inovação" e "Faça parte" com o site `inovadiamantina.com.br`.
- Em vertical 9:16, deixe o texto no terço de cima e fora das áreas seguras de interface (veja `DESIGN.md`).
- Entregue o roteiro com: formato, duração alvo, falas, beat visual por fala e técnica visual.

## Limites

- Não invente marcos de Diamantina, nem números, parceiros, prêmios ou depoimentos.
- Pessoa real só com autorização escrita; pessoa fictícia pode, de qualquer idade, rotulada como ficção.
- Nada sexual ou degradante.
- Ficção não pode parecer registro real do Inova.
- Sem obra ou marca de terceiros sem licença.
- "Pacto pela Inovação" só em conteúdo retrospectivo sobre o evento encerrado, nunca como assinatura.
- Referências do Pinterest ou do Instagram são inspiração, nunca asset.
- Toda peça com IA leva na legenda: "Narração com voz sintética." e, se houver imagens de IA, a identificação delas.

## Erros comuns

- Propor um formato que exige mídia real sem avisar que precisa de autorização.
- Roteiro com frases longas: a voz corre e o texto não cabe na tela.
- Juntar técnicas demais e a peça perde identidade.
- Pôr dado inventado "só para o rascunho": rascunho circula, então não invente.
