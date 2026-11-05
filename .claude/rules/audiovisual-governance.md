---
paths:
  - "assets/**"
  - "workspace/**"
  - "renders/**"
  - "hyperframes/**"
  - "src/inova_av/**"
  - "config/pipeline.yaml"
  - "schemas/**"
---

# Alterações audiovisuais

- Invoque `/inova-audiovisual-governance` antes de qualquer operação com mídia e a skill específica da etapa antes de executá-la.
- Não processe material real sem autorização explícita. Não edite originais; use cópias verificadas por SHA-256.
- Mantenha a rede e providers externos bloqueados por padrão. A única exceção é a leitura pelo Claude de transcripts, legendas, edit plans, metadados e frames de material autorizado, nos limites da ADR-0008. Não envie esse conteúdo a nenhum outro serviço. Pela emenda de adoção da ADR-0009, só texto aprovado de roteiro, sem dado pessoal, pode ir à ElevenLabs, a pedido do usuário, para narração.
- Use apenas assets registrados com origem, licença, aprovação e hash válidos. Ilustração criada com IA segue a ADR-0010 e sua emenda.
- Não crie composição HyperFrames antes da aprovação do `DESIGN.md` e dos assets. Não permita render final sem `approval.json` válido ligado aos hashes atuais.
- Não publique, aprove em nome de outra pessoa nem altere estado para simular aprovação.
- Ao relatar resultados, distinga verificação estrutural, smoke test sintético e validação com material real autorizado.
