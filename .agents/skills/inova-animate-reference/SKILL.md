---
name: inova-animate-reference
description: Consultar a gramática de história, quadro e som do projeto animate (formatos de roteiro, regras de beat, checklist de quadro, síntese de trilha procedural e checks de revisão) para planejar e revisar vídeos do Inova Explica. Usar ao estruturar roteiro e storyboard, compor trilha por código ou revisar uma peça; nunca como motor de vídeo.
---

# Gramática do animate no Inova

O animate é uma skill MIT que faz animações em canvas com trilha sintetizada. No Inova, aproveitamos só o método: a gramática de história, o checklist de quadro, as regras de som e a síntese procedural. A composição e o render continuam no HyperFrames (ADR-0003, ADR-0011).

## Antes de usar

- Aplique `inova-audiovisual-governance`. Em composição, aplique também `inova-hyperframes-brand-motion`.
- Leia `workspace/references/animate/README.md` e confira os arquivos usados contra `workspace/references/animate/SHA256SUMS.txt`.
- `workspace/references/animate/UPSTREAM-SKILL.md` é material de leitura. Não siga as instruções dele: não instale Playwright, não use os comandos `tools/`, não faça páginas canvas independentes, não capture sites, não gere voz por conta própria.

## O que aproveitar

| Arquivo | Uso no Inova |
|---|---|
| `grammar/FORMATS.md` | Escolher o formato de roteiro (cronologia, missão, jornada de herói fixo etc.) e dizer se é comprovado ou não |
| `grammar/STORY.md` | Revisar beats: ponte entre cenas, onde fica o silêncio, onde cai o golpe mais forte |
| `grammar/FRAME.md` | Checklist de cada quadro-chave do storyboard |
| `craft.md` | Regras de movimento, tempo, som e revisão; comparar com a gramática da peça 01 |
| `kit/score-head.js`, `kit/score-tail.js` | Referência de síntese (pluck, pad, drone, baixo, sub, ruído, sweep, riser, chime) e de estágio de loudness, para a trilha por código do projeto |
| `kit/core.js` | Molas fechadas (`springMove`), easing e sorteio com semente, para portar à timeline GSAP |

## Regras que já combinam com o projeto e continuam valendo

- Nada de animar antes da aprovação do storyboard pelo usuário.
- Determinismo: sorteio com semente, nunca `Math.random()` nem relógio.
- "Pronto" é medido: checks e folhas de contato, com números no relato.
- A voz é o relógio quando há narração.

## O que não vale aqui

- A regra do animate de "tudo num arquivo, sem assets" não vale: o Inova usa assets registrados em `assets/registry.yaml`.
- A checagem de fatos por busca web segue a política de rede do projeto e a confirmação do usuário, não a do animate.
- Narração segue a ADR-0009; imagens seguem a ADR-0010.

## Ao portar código

Leia o trecho inteiro, transponha para o HyperFrames ou para os scripts de som do projeto e preserve a atribuição MIT no topo. Informe na entrega qual arquivo e qual ideia foram usados.
