---
name: inova-video-luz-desenha
description: Usar quando um vídeo do Inova pedir o estilo "a luz desenha a cena" (line art que se acende seguindo uma faísca, adotado no Inova Explica 02), ou quando uma animação de traço revelado ficar lenta demais com filtros SVG no HyperFrames. Traz os scripts de mapa de tempo e de pré-render, os parâmetros testados e como a composição usa a camada pré-renderizada.
---

# A luz desenha a cena

Uma faísca percorre um caminho, e o traço de uma line art se acende atrás dela: primeiro branco, depois nas cores da marca. Antes da luz, o desenho aparece apagado, em azul-acinzentado fraco. O traço ferve de leve (boil) a 12 quadros por segundo.

**Arquitetura:**
- **Python + FFmpeg** pré-renderizam a camada de traço de cada cena num vídeo H.264, em 2× a resolução da imagem.
- **HyperFrames** cuida da câmera, da faísca, do texto, do logo e do áudio.
- O vídeo do traço entra com `mix-blend-mode: screen` sobre um fundo navy radial.

Filtros SVG por quadro levavam cerca de 30 s por quadro. Pré-renderizado, o snapshot cai para cerca de 4 s e 300 quadros renderizam em cerca de 73 s.

## 1. Imagem

- Gere line art com `$inova-codex-imagegen`: traço escuro sobre fundo claro, sem sombreado chapado. Use o mesmo cabeçalho de estilo em todas as cenas da peça.
- Em 9:16, a resolução testada é 941×1672. Cenas largas (telhados) podem ser 1897×829.
- Cena final com céu livre no alto, se o diamante for desenhado ali.

## 2. Caminho da faísca: `cam/<cena>.json`

```json
{"pontos": [[157,760,0],[120,1080,0.5],[392,1168,1.0],[486,1395,1.6],[596,1098,2.2],[800,1450,3.4]],
 "vel": 380, "custo_vazio": 30, "span": 4}
```

- `pontos`: `[x, y, t]` em pixels da imagem, com `t` em segundos desde o início do caminho. São pontos de passagem por onde a luz entra. Comece pelo personagem ou pelo objeto que a fala cita.
- `vel`: velocidade em px/s ao longo do traço. 380 serve para cenas de 4 s; a cidade inteira usou 200, para não acender tudo cedo demais.
- `custo_vazio`: multiplicador do custo de atravessar o fundo. 30 mantém a luz andando pelo desenho.
- `span`: duração codificada no mapa, em segundos (4 em cenas comuns, 5 em cenas grandes).

## 3. Mapa de tempo

Os scripts ficam em `.agents/skills/inova-video-luz-desenha/scripts/`. Rode a partir da pasta da peça, com o caminho completo deles.

```bash
"$PY" -I scripts/tempo_traco.py <imagem.png> cam/<cena>.json mapas <cena> [escala=0.5]
```

O script roda um Dijkstra multi-fonte sobre a tinta, guiado pelo caminho, e gera:
- `<cena>-linhas.png`: a máscara do traço;
- `<cena>-tempo.png`: o instante de cada pixel, dividido por `span`;
- `<cena>-faisca.json`: o caminho densificado, que a composição usa para mover a faísca.

**Confira o percentil 99 do tempo:** ele deve ficar perto de `span`. Se a cena inteira acende cedo, baixe `vel`.

## 4. Pré-render da camada de traço

```bash
"$PY" -I scripts/bake_traco.py mapas comp/assets/traco-<x>.mp4 <cena> <span> <t0> <t_ini> <t_fim> <s_mundo> [pose2 t_troca]
```

| Argumento | Significado |
|-----------|-------------|
| `span` | o mesmo valor do `cam/<cena>.json` |
| `t0` | instante do vídeo final em que a luz começa a andar |
| `t_ini`, `t_fim` | janela do vídeo do traço; comece um pouco antes de `t0` e termine depois da troca de cena |
| `s_mundo` | escala da imagem para o quadro (1080/941 = 1.14771 em 9:16) |
| `pose2`, `t_troca` | opcional: outra line art com a mesma composição (personagem levanta a cabeça, sorri), trocada em `t_troca` |

- O script também salva `<cena>-apagado.png`, que serve para aberturas com a cidade apagada.
- Use `INOVA_FFMPEG` para apontar outro FFmpeg.
- Pré-renderizar todas as cenas de um vídeo de 54 s levou cerca de 10 minutos; rode em segundo plano.
- Guarde as linhas de comando num `bakes.txt` para refazer só a cena que mudou.

## 5. Composição

Num gerador `gen-<peça>.mjs`, que escreve `comp/index.html`, cada cena é um palco com:
- `img`, `W`, `H`;
- `s` (escala) e `oy` (deslocamento vertical);
- `t0`, `v0` e `v1` (janela do vídeo).

**Câmera:**
- A cena entra com zoom (cerca de 2,6×) num ponto e abre.
- Ela deriva de leve.
- Sai mergulhando num ponto (janela, tela, porta), com crossfade de 0,3 s para a próxima.
- Converta os pontos sempre em coordenadas da imagem.

**Faísca:** um ponto branco com brilho, movido por GSAP sobre os pontos de `<cena>-faisca.json`. Ela fica acesa desde o primeiro quadro da cena.

**Diamante final:**
- Desenhe as seis linhas do diamante da logo com `pathLength=1` e `stroke-dashoffset`.
- Os nós aparecem em seguida.
- Use as proporções medidas no logo registrado: largura do topo 0,606W, cintura +0,258W, ponta +0,516W abaixo da cintura.

**Texto:** palavra por palavra, com os tempos de `palavras.json` (`$inova-video-voz-e-trilha`).

**Exemplo completo:** `C:\Users\vtham\inova-audiovisual-estudos\video02\gen-video02.mjs` e `bakes.txt`, na mesma pasta.

## Erros comuns

| Sintoma | Causa e correção |
|---------|------------------|
| A cena acende quase toda no primeiro segundo | `vel` alta demais para a área; baixe para 200–250 e refaça o mapa |
| A luz pula pelo fundo | `custo_vazio` baixo ou pontos fora do traço; suba para 30 ou mais e ponha os pontos sobre linhas |
| Mergulho de câmera mira o lugar errado | coordenada em px do quadro em vez de px da imagem |
| Zoom borrado | imagem pequena para o zoom; peça uma versão maior da cena ao Codex ou reduza o zoom |
| Faísca aparece depois do traço | a faísca começa em `t0`; ponha a cena em `v0` antes de `t0` |
| `-tempo.png` ausente ao copiar mapas | a pose 2 só precisa de `-linhas.png`; a pose 1 precisa de linhas e tempo |
