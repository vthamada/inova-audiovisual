# ADR-0011 — 3D com Blender e three.js como apoio ao HyperFrames

- Status: Aceito
- Data: 2026-11-22
- Decisores: equipe Inova Diamantina
- Aprovação: usuário, 2026-11-22 ("Sim, fazer a prova")
- Relacionados: ADR-0003, ADR-0010 (emenda 3), `docs/implementation/inova-explica-ecossistema-02.md`

## Contexto

O Inova Explica 02 ("Vesperata") pede movimento de câmera com profundidade real, fios de luz em 3D e partículas que formam o diamante da logo. Vídeo gerado por IA não está disponível no plano da conta ElevenLabs. O zoom sobre um quadro parado não dá paralaxe.

A emenda 3 da ADR-0010 permite ferramentas locais de criação, com o OK do usuário. A ADR-0003 mantém o HyperFrames como único motor principal de composição, e o `CLAUDE.md` pede avaliação documentada antes de nova dependência.

## Decisão

O HyperFrames continua sendo o motor de composição e render final. Duas ferramentas entram como apoio:

| Ferramenta | Papel | Entrada no fluxo |
|---|---|---|
| **Blender 5.2.2 LTS** (já instalado pelo usuário, `C:\Program Files\Blender Foundation\Blender 5.2\`) | Gerar planos de câmera em 3D, como projeção de câmera de quadros gerados por IA sobre geometria simples | Roda sem interface, por script Python versionável; a saída (vídeo ou sequência de imagens) vira asset registrado e entra no HyperFrames como mídia |
| **three.js** (licença MIT, versão exata fixada no `package.json` na instalação) | Fios de luz, partículas e montagem do diamante em WebGL, dentro da composição | Dependência npm local, sem CDN; a cena segue o tempo da linha do tempo do HyperFrames |

## Regras

- **Determinismo:** cena three.js comandada pelo tempo da composição, nunca pelo relógio nem por `requestAnimationFrame` livre; sorteios com semente fixa. No Blender, script, sementes e versão registrados.
- **Render:** o HyperFrames captura WebGL com a GPU local (`--browser-gpu` em modo automático). A placa atual é uma RTX 3050 de 4 GB, então as cenas devem ser leves.
- **Rastreabilidade:** cada saída do Blender leva script, versão, hashes das imagens de entrada e da saída.
- **Instalação:** three.js só é instalado com versão exata e o lockfile atualizado. Outras ferramentas 3D, plugins ou add-ons precisam de novo OK.
- **Limites da emenda 3 da ADR-0010:** continuam valendo para tudo o que for criado com estas ferramentas.

## Consequências

- **Positivas:** paralaxe real, movimentos de câmera contínuos e efeitos 3D sem serviço externo nem custo de créditos.
- **Negativas:** mais tempo de produção e de render, e risco de aparência "computação gráfica" se a geometria não acompanhar bem a imagem projetada.

## Verificação

A primeira prova usa o quadro de teste da rua (`rua-noite.png`, SHA-256 `86554594…`), só como teste interno, para comparar a projeção de câmera com o zoom plano.
