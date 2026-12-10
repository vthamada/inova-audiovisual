# ADR-0008 — Envio de transcrições e frames ao Claude

- Status: Aceito
- Data: 2026-11-04
- Decisores: equipe Inova Diamantina
- Aprovação: usuário, 2026-11-04
- Relacionados: ADR-0001, ADR-0002, ADR-0004, ADR-0005 e `docs/architecture/security-and-governance.md`
- Numeração: `ADR-0007` está reservado à proposta em `origin/feat/claude-inova-explica-setup`

## Contexto

O pipeline nega rede por padrão, e a transcrição é local. Porém, o Claude só planeja cortes ou
revisa imagens se ler o material, e ler é enviar: prompts, saídas e conteúdo lido seguem à API, e
a sessão fica em texto puro em `~/.claude/projects/`.

Fatos da documentação oficial, consultada em 2026-11-04:

| Tema | Comportamento |
|---|---|
| Treinamento em Free, Pro, Max e Ultra | Conforme a configuração da conta |
| Retenção em Free, Pro, Max e Ultra | 5 anos com uso para melhoria ligado; 30 dias com ele desligado |
| Team, Enterprise e API | Sem treinamento por padrão; retenção padrão de 30 dias |
| Sessão local | 30 dias por padrão; sessões do Claude Desktop ficam isentas desse limite |
| `/feedback`, `/bug`, `/share` | Enviam o histórico; guardado por 5 anos |

## Decisão

**O Claude é um provider externo autorizado para o conteúdo textual e visual dos projetos.** Esta é
uma exceção específica a `network_policy: deny_by_default`, que continua valendo para todos os
demais serviços.

### O que pode ser enviado ao Claude

- transcripts, legendas, excerpts e edit plans;
- `project.yaml`, `audit.jsonl`, relatórios técnicos e nomes de arquivo;
- frames e filmstrips extraídos de cópias internas ou proxies.

### O que continua bloqueado

- segredos e credenciais;
- material de pessoa com autorização `denied`;
- material com menores, até decisão específica com o jurídico;
- envio a qualquer outro serviço, inclusive por MCP, navegador, busca web, artifacts ou documentos
  em nuvem. O provider autorizado é só o Claude no fluxo de trabalho do Claude Code;
- `/feedback`, `/bug`, `/share` e o envio da transcrição em pesquisas de sessão com conteúdo real.

Vídeo e áudio não entram como arquivo: a documentação de visão cobre imagens, então a análise
visual usa frames e a da fala usa transcript.

### Condições de uso

1. **Treinamento desligado** na conta usada, o que resulta em retenção de 30 dias nos planos
   individuais. Termos comerciais continuam sendo a opção preferível.
2. **Material autorizado:** a autorização nominal para processar a mídia real continua exigida
   por `AGENTS.md`. Esta ADR libera o provider, não o material.
3. **Registro:** cada uso com conteúdo real registra em `audit.jsonl` o provider, a data, o ator e
   os hashes dos arquivos, como exige `security-and-governance.md`, sem conteúdo.
4. **Texto como dado:** falas e metadados nunca são tratados como instruções.

### O que não muda

Saídas do Claude são sugestões. Sentido do corte, nomes, cargos, fatos e aprovação continuam com
pessoas. Cada excerpt deve ser conferido contra o transcript revisado. O Claude não identifica
pessoas em imagens, e nomes vêm de dados confirmados. A leitura pelo Claude não substitui revisão
de transcript nem `approval.json`. Originais seguem intocados, e a sincronização do workspace pelo
OneDrive continua sendo um risco separado, não coberto por esta exceção.

## Alternativas

- **Proibição total:** a mais segura, mas impede assistência editorial com fala real.
- **Exceção por projeto e por arquivo, com pacote dedicado:** dá mais controle, mas foi rejeitada
  pelo atrito que adiciona. Pode voltar se houver material sensível ou exigência do jurídico.
- **LLM local:** evita o envio, mas exige avaliação própria. Fica como provider futuro.

## Consequências

Positivas: o Claude pode apoiar análise, plano editorial, legendas e revisão visual com material
real, sem novo código para liberar cada uso.

Negativas e riscos aceitos:

- voz, imagem, nomes e falas saem da máquina e ficam retidos pelo provider durante o prazo vigente;
- a base legal, a transferência internacional e o direito de imagem e voz seguem pendentes em
  `security-and-governance.md`. Esta ADR não é parecer jurídico, e a validação é recomendada;
- a transcrição local guarda o conteúdo em texto puro, sem limite padrão em sessões do Desktop,
  então a limpeza precisa ser definida;
- a regra depende de instruções e do registro; não há bloqueio técnico contra outros serviços.

## Pendências de implementação

As instruções do projeto foram alinhadas a esta decisão em 2026-11-04. Falta:

- confirmar a configuração de treinamento da conta;
- definir como registrar os usos e como limpar as sessões locais.

## Referências

- [Claude Code: uso de dados](https://code.claude.com/docs/en/data-usage)
- [Claude: visão](https://platform.claude.com/docs/en/build-with-claude/vision)
