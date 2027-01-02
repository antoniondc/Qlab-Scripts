[Início](/Qlab-Scripts/pt/docs/Home/) › [Sumário](/Qlab-Scripts/pt/) › Desenvolvimento

# 🧩 Arquitetura

- **Repository · Scripts** → Manager
- **Manager** → Applescript Utilities.scpt
- **Manager** → Implementação compilação
- **Manager** → Recall fonte
- **Recall source** → importar Script Cue em um workspace
- **Script Cue in a workspace** → runRecall Applescript Utilities.scpt
- **Applescript Utilities.scpt** → implementação compilada runLinked
- **Compiled implementation** → QLab workspace por ID

O Manager combina arquivos comuns e uma árvore de versão principal. Uma fonte como o `Scripts/V5/Cue/Add Cue.applescript` é enviada como `Cue:Add Cue.scpt` dentro da versão selecionada. A fonte do Recall permanece editável.

Ao entrar, o Utilities captura um contexto workspace. Uma chamada ligada passa- a para a implementação, que verifica o maior, workspace e [execution policy](/Qlab-Scripts/pt/docs/Recalls/#edit-mode-e-show-mode). Use o workspace capturado para as ações subsequentes. Um segundo workspace pode ganhar foco durante uma janela.

Ver [AppleScript Utilities](/Qlab-Scripts/pt/docs/Utilities/), [coding standards](/Qlab-Scripts/pt/docs/Coding-Standards/) e [Manager internals](/Qlab-Scripts/pt/docs/Manager/).
