---
name: inova-video-edicao
description: Usar quando for revisar, corrigir ou entregar um vídeo do Inova já montado. Vale para pedidos do usuário como "ajusta o texto", "troca a voz", "muda essa cena" ou "o diamante ficou cortado", para refazer o render depois de uma mudança e para conferir quadros, áudio e duração. Cobre a revisão por snapshots, o render em segundo plano, a verificação com ffprobe e loudness, a prévia leve, o arquivamento com SHA-256 e o registro da entrega.
---

# Editar, verificar e entregar

## Onde mexer para cada pedido

| Pedido do usuário | Onde mudar | O que refazer |
|-------------------|------------|---------------|
| Texto ou palavra errada | roteiro e texto da voz | voz (5), `audio.py`, gerador, render |
| Tempo de uma fala | `INICIO` em `audio.py` | `audio.py`, gerador, render |
| Voz ruim | motor ou tomada (`/inova-video-voz-e-trilha`) | voz, `audio.py`, gerador, render |
| Cena feia ou errada | prompt da imagem (`/inova-codex-imagegen`) | imagem, mapa, pré-render só dessa cena, render |
| Luz acendendo rápido demais | `vel` em `cam/<cena>.json` | mapa e pré-render dessa cena, render |
| Posição de texto, logo ou diamante | constantes do gerador `gen-<peça>.mjs` | gerador, lint, check, snapshot, render |
| Volume | `loudnorm` sobre `mix.wav` | mix-norm e render |

Mude o dado e gere de novo. Não edite `comp/index.html` à mão, porque o próximo `gen` apaga a mudança.

## Revisão antes do render

1. `lint` e `check` sem erros. Um `info` de fonte substituída pode ficar, mas anote.
2. Snapshots nos momentos que importam: um por cena, as transições, o texto mais longo, o diamante e o fecho.
   ```bash
   "$N" "$HF" snapshot . --at 1.5,4.5,7.0,11.5,20.5,30.0,39.8,41.0,48.5,51.5 --no-end --describe false -o ../snaps
   ```
3. Leia as pranchas `snaps/contact-sheet-*.jpg` e procure:
   - texto encostando ou sobrepondo arte;
   - palavra cortada;
   - logo deformado;
   - diamante colado no texto;
   - quadro vazio;
   - cena fora de enquadramento.
4. Para conferir só o que mudou, tire um snapshot do instante corrigido numa pasta nova.

## Render e verificação

Rode o render em segundo plano e espere a notificação, sem polling. Depois:

```bash
"$FF/ffprobe.exe" -v error -show_entries stream=codec_type,codec_name,width,height,nb_frames,sample_rate:format=duration -of compact video.mp4
"$FF/ffmpeg.exe" -hide_banner -i video.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:"
"$FF/ffmpeg.exe" -y -loglevel error -i video.mp4 -vf "select='not(mod(n\,90))',scale=180:320,tile=9x2" -frames:v 1 prancha.png
```

O vídeo passa se tiver:
- vídeo H.264 com as dimensões do canal (1080×1920 em reel e story);
- `nb_frames` igual a duração × 30;
- áudio AAC a 48 kHz;
- duração exata;
- loudness perto de −14 LUFS e pico abaixo de −1 dBFS;
- prancha sem quadro preto ou quebrado.

Para a verificação formal, use `/inova-render-verification`.

## Entrega

1. **Prévia leve.** O envio ao celular tem limite de 30 MiB, e o 1080p de 54 s tem cerca de 90 MiB:
   ```bash
   "$FF/ffmpeg.exe" -y -loglevel error -i video.mp4 -vf scale=720:1280 -c:v libx264 -b:v 3500k -maxrate 4000k -bufsize 8000k -preset slow -c:a aac -b:a 160k -movflags +faststart video-previa.mp4
   ```
2. **Versões:** cada rodada ganha sufixo (`-rascunho`, `-rascunho-v2`). Não sobrescreva a versão que o usuário já viu.
3. **Hashes:** acrescente ao `SHA256SUMS.txt` da peça os vídeos, a prancha, a legenda, os scripts, o texto e o áudio da voz e o mix.
4. **Legenda:** `legenda-rascunho.txt`, marcada "RASCUNHO PARA VALIDAÇÃO — não publicar", com as identificações de IA exigidas.
5. **Registro:** acrescente uma seção ao doc da peça em `docs/implementation/` com:
   - data e pedido do usuário (entre aspas, palavra por palavra);
   - o que mudou;
   - motores, vozes e modelos, com os hashes;
   - a verificação feita;
   - a classe de evidência: estrutural, smoke sintético ou validação com material real autorizado;
   - o que segue pendente.
6. **Envio:** mande a prévia e a prancha ao usuário. Diga onde está o 1080p e peça validação com uma pergunta.

## Nunca

- Publicar, postar ou enviar a terceiros.
- Aprovar em nome do usuário ou chamar rascunho de final.
- Commitar mídia, render, mapa ou áudio. O Git guarda só código, skills e documentação.
- Esconder um problema que você viu: diga o que ficou fraco, mesmo que o usuário não tenha notado.
