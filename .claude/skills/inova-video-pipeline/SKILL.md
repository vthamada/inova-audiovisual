---
name: inova-video-pipeline
description: Usar quando for criar um vídeo novo do Inova Diamantina do começo ao fim (Inova Explica, explicativo, convite, série, vertical 9:16 ou 16:9), ou quando um agente não souber por onde começar a produção audiovisual. Cobre a ordem das etapas, os gates de cada uma, o toolchain local e qual skill chamar em cada passo, de ideia e roteiro até imagens, voz, trilha, composição HyperFrames, render e entrega para validação.
---

# Vídeo do Inova, do zero à entrega

Esta skill é o mapa. As técnicas ficam nas skills de cada etapa. Nenhuma etapa vale como aprovada porque esta skill a descreve: quem aprova é o usuário, em chat, e cada aprovação vale só para o que foi mostrado.

## Antes de começar

1. Invoque `/inova-audiovisual-governance` antes de executar esta skill.
2. Leia `AGENTS.md`, `DESIGN.md`, `config/pipeline.yaml`, `config/channels/<canal>.yaml` e as ADRs 0008, 0009 e 0010.
3. Classifique a peça:
   - **Estudo ou rascunho para validação:** pode usar roteiro e imagens ainda não aprovados. Fica fora do Git, em `C:\Users\vtham\inova-audiovisual-estudos\<peça>\`, e é sempre chamado de rascunho ou smoke sintético.
   - **Peça institucional:** só depois de `DESIGN.md` aprovado para composições, assets registrados em `assets/registry.yaml` e `approval.json` íntegro para o render final. Enquanto `DESIGN.md` estiver pendente, pare antes de criar composição institucional e diga qual gate está fechado.
4. Mídia real (foto, vídeo ou voz de pessoa real) exige autorização explícita e nunca vai a gerador.

## Etapas

| # | Etapa | Saída | Skill | Gate antes de seguir |
|---|-------|-------|-------|----------------------|
| 1 | Ideia e formato | formato, duração, canal, gancho | `/inova-video-ideias` | usuário escolhe o formato |
| 2 | Roteiro | falas numeradas (01, 02…), uma ideia por fala | `/inova-video-ideias`, `/inova-animate-reference` | texto sem dado pessoal; aprovação do usuário para peça final |
| 3 | Storyboard | um beat visual por fala, com tempo | `/inova-animate-reference`, `/inova-mg-styles-reference` | cada beat tem uma imagem ou um movimento definido |
| 4 | Imagens | PNG + JSON de registro por cena | `/inova-codex-imagegen` | uma imagem por execução; o usuário vê antes de seguir |
| 5 | Voz e trilha | `voz.wav`, `trilha.wav`, `mix-norm.wav`, `palavras.json` | `/inova-video-voz-e-trilha` | geração com ElevenLabs só a pedido do usuário |
| 6 | Composição | `comp/index.html` gerado por script | `/inova-hyperframes-brand-motion`, `/inova-video-luz-desenha` | lint e check sem erros |
| 7 | Revisão por quadros | snapshots e prancha | `/inova-video-edicao` | quadros lidos e problemas corrigidos |
| 8 | Render, verificação e entrega | MP4, prévia leve, SHA256SUMS, legenda | `/inova-video-edicao`, `/inova-render-verification` | ffprobe e loudness conferidos |
| 9 | Registro | seção no doc da peça em `docs/implementation/` | — | classe de evidência escrita |

Volte à etapa certa quando o usuário pedir mudança: voz ruim volta à 5, texto errado à 2, cena feia à 4.

## Toolchain (Git Bash)

```bash
R="/c/Users/vtham/Desktop/GitHub/inova-audiovisual"   # raiz do repositório; confira se a pasta mudou
N="$R/.tools/node-v24.18.0-win-x64/node.exe"
HF="$R/node_modules/hyperframes/dist/cli.js"
FF="$R/.tools/ffmpeg-9.0.2-essentials_build/bin"                        # FFmpeg fixado em config/pipeline.yaml
PY="C:/Users/vtham/AppData/Local/Programs/Python/Python312/python.exe"   # numpy, scipy, PIL; soundfile só no ambiente do OmniVoice, se reinstalado
export PATH="$R/.tools/node-v24.18.0-win-x64:$FF:$PATH"
export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1 HYPERFRAMES_NO_UPDATE_CHECK=1 HYPERFRAMES_NO_AUTO_INSTALL=1
unset GEMINI_API_KEY
cd "<peça>/comp"
"$N" "$HF" lint .
"$N" "$HF" check .
"$N" "$HF" snapshot . --at 1.5,4.5,9.0 --no-end --describe false -o ../snaps
"$N" "$HF" render . -o ../<peça>-rascunho.mp4 -f 30 -q standard --quiet    # em segundo plano: leva minutos
```

- Rode Python com `-I`.
- No PowerShell, use `npm.cmd` e `npx.cmd`.
- Confira a versão do FFmpeg antes de confiar num resultado de áudio ou vídeo.

## Estrutura de pasta de uma peça

```
<peça>/
  roteiro.md            falas numeradas e tempos
  cam/<cena>.json       caminhos da faísca (se usar luz que desenha)
  mapas/                mapas de tempo gerados
  voz/ ou voz-eleven/   áudio da voz + texto enviado + registro
  audio.py              monta voz, trilha e mix
  gen-<peça>.mjs        gera comp/index.html a partir dos dados
  comp/                 index.html, meta.json, gsap.min.js local, assets/
  snaps/                snapshots e pranchas
  SHA256SUMS.txt
  legenda-rascunho.txt
```

Gere `index.html` por script, a partir de tempos e textos em dados. Mudar uma fala vira mudar um número, e não editar HTML à mão.

## Regras de composição que valem sempre

- HyperFrames é o único motor. Não instale Remotion, outro motor, pacote ou template.
- Use só arquivos locais: GSAP copiado em `comp/`, sem CDN, sem fonte remota, sem `Math.random`, sem relógio de parede.
- Toda mídia é `class="clip"` com `data-start`, `data-duration` e `data-track-index`.
- O logo é o arquivo registrado (`brand.logo-horizontal-clara`), com hash conferido. Não recrie a assinatura "Ecossistema de Inovação" sobre o logo.
- A assinatura institucional é "Inova Diamantina — Ecossistema de Inovação". "Pacto pela Inovação" não é assinatura.
- Não invente marcos de Diamantina, números, parceiros nem resultados. Ficção é rotulada como ficção.

## Erros comuns

| Erro | Correção |
|------|----------|
| Filtros SVG pesados por quadro (cerca de 30 s por quadro) | Pré-renderize a camada pesada em vídeo com Python e FFmpeg e deixe a câmera para o HyperFrames |
| Caminho com espaço sem aspas no bash | Cite sempre `"$R"`, `"$N"`, `"$HF"` |
| Texto entrando fora da fala | Use os tempos de palavra da voz (`palavras.json`), nunca estimativa |
| Render longo em primeiro plano | Rode em segundo plano e espere a notificação |
| Chamar o rascunho de final | Rascunho é smoke sintético até haver `approval.json` |
