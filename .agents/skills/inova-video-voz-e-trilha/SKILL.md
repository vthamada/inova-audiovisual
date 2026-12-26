---
name: inova-video-voz-e-trilha
description: Usar quando um vídeo do Inova precisar de narração, trilha ou mixagem; quando a voz ficar ruim, sem fluidez ou fora do tom da série; ou quando o texto na tela não acompanhar a fala. Cobre a narração com ElevenLabs (voz da série) e com o OmniVoice local, os tempos de palavra para sincronizar o texto, a trilha sintetizada por código, a mixagem com ducking e a normalização de loudness.
---

# Voz, trilha e mix

## Escolha da voz

| Motor | Quando usar | Regras |
|-------|-------------|--------|
| **ElevenLabs, voz "Carla - Institutional"** (`m151rjrbWXbBqyq56tly`, modelo `eleven_v4`) | voz da série Inova Explica, preferida pelo usuário | só a pedido do usuário; envia só o texto aprovado do roteiro, sem dado pessoal; só voz pronta da biblioteca, sem clonar nem criar voz; registra cada uso (ADR-0009) |
| **OmniVoice local** (voz desenhada `female, middle-aged, moderate pitch`, semente 20261124) | quando não pode haver egress ou para estudo offline | uso não comercial declarado pelo usuário; peça publicada leva os créditos da ADR-0009; nunca clonar voz real nem usar áudio da ElevenLabs como referência |

Narre **o texto inteiro numa tomada só** e corte depois. Gerar fala por fala deixou a entonação quebrada, e o usuário reprovou: "A voz ficou ruim".

## ElevenLabs passo a passo

1. Escreva o texto do roteiro com uma linha em branco entre as falas. Grave esse texto em `voz-eleven/texto.txt`.
2. Gere com `creative_generate_speech`: `model_id: eleven_v4`, `voice_id: m151rjrbWXbBqyq56tly`, `generations_count: 1`. Não repita a chamada para tentar de novo: cada chamada cobra créditos.
3. Leia o resultado com `creative_get_flow_run_status`. Ele traz `content_url` e `words`, uma lista de `{text, start, end}` em segundos.
4. Baixe o MP3 com `curl -s -o voz-eleven/narracao.mp3 "<content_url>"`.
5. Salve os tempos em `voz-eleven/palavras-eleven.json`, no formato `[[palavra, ini, fim], ...]`, junto com serviço, voz, modelo, data, id da geração e créditos.
6. Registre no doc da peça os hashes SHA-256 do texto e do áudio. Registre o conteúdo só por hash.

## Cortar a tomada única por fala

Para cada fala, com `c` palavras a partir do índice `k`:

```python
ws = W[k:k+c]                                   # [palavra, ini, fim] da fala
ant = W[k-1][2] if k else 0.0                   # fim da palavra anterior
prox = W[k+c][1] if k+c < len(W) else ws[-1][2] + 0.6
s0 = max(ws[0][1] - 0.06, (ant + ws[0][1]) / 2)        # corte no meio do silêncio
s1 = min(ws[-1][2] + 0.3, (ws[-1][2] + prox) / 2)
seg = src[int(s0*SR):int(s1*SR)]                # fade de 12 ms nas pontas
# a fala entra em INICIO[id]; cada palavra vai para INICIO[id] + w.ini - s0
```

- Confira com `assert` que a soma das contagens fecha com o total de palavras.
- Saída: `palavras.json` com `frases: [{id, texto, ini, fim, palavras: [{w, ini}]}]`. A composição lê esse arquivo para o texto entrar palavra por palavra no instante exato.
- Se uma fala ficar mais longa que a cena, mova o `INICIO` das falas seguintes, e não a animação.

Exemplo completo: `C:\Users\vtham\inova-audiovisual-estudos\video02\audio.py` (modo ElevenLabs quando existe `palavras-eleven.json`; senão, OmniVoice por fala).

## Trilha por código

- Sintetize em numpy, a 48 kHz, sem samples de terceiros. Para a gramática de síntese, veja `$inova-animate-reference`; para amostras CC0, `$inova-mg-styles-reference`.
- A trilha conta a história: cada camada entra quando entra um ator. No vídeo 02:
  - vento na abertura;
  - nota única quando a ideia aparece;
  - repetição quando ela cresce;
  - segunda voz e pad na universidade;
  - baixo na startup;
  - pulso no poder público;
  - shaker na comunidade;
  - batida e pad cheio na cidade;
  - acorde final (Cmaj9) no "ecossistema";
  - sino no "Faça parte".
- O ciclo testado é Am–F–C–G a 96 bpm.
- Ponha um reverb simples por delays e ducking da trilha sob a voz.

## Mix e loudness

```bash
"$FF/ffmpeg.exe" -y -loglevel error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 mix-norm.wav
"$FF/ffmpeg.exe" -hide_banner -i video.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:"
```

- O alvo é cerca de −14 LUFS integrado, com pico de −1,5 dBFS.
- Meça de novo **no MP4 renderizado**: o encoder AAC muda o valor (um mix de −14 saiu a −12 no render). Se passar de −13 LUFS, normalize de novo e renderize outra vez.

## Legenda

Toda peça com voz sintética leva: "Narração com voz sintética." Com imagens de IA, acrescente a identificação delas; com ficção, "História e personagens fictícios". Com OmniVoice, acrescente os créditos exigidos pela ADR-0009. Sem OmniVoice, retire esses créditos.

## Erros comuns

| Sintoma | Correção |
|---------|----------|
| Voz robótica, sem fluidez entre frases | tomada única do texto todo, e não fala por fala |
| Texto adiantado ou atrasado | use `words` da ElevenLabs; tempos proporcionais ao tamanho da palavra erram |
| Cortes engolindo sílabas | corte no meio do silêncio entre palavras, com fade curto |
| Trilha cobrindo a voz | aumente o ducking sob a voz e baixe o ganho da trilha antes do loudnorm |
| Créditos de motor errado na legenda | a legenda cita só o motor que foi usado |
