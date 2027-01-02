[Início](/Qlab-Scripts/pt/docs/Home/) › [Sumário](/Qlab-Scripts/pt/) › Desenvolvimento

# ⚙️ Prioridade das configurações

Para chaves usando um inicializador compartilhado, o primeiro valor aplicável ganha.

1. Atribuições de chamadas explícitas, incluindo `false`, `0` e `""`.
2. Um item `WORKSPACE_DEFAULTS` digitado com o ID workspace.
3. O retorno da biblioteca em [Applescript Utilities](/Qlab-Scripts/pt/docs/Utilities/).

Veja [Criar um Recall](/Qlab-Scripts/pt/docs/Creating-a-Recall/) para um exemplo preset.

## Como o Add Cue escolhe um destino

Em **Add Cue - Audio**, `--set TARGET_LIST_NAME to ""` é comentado. O Recall deixa o destino desativado, por isso o Utilities verifica o perfil workspace e volta para `""` (a lista atual).

Se o workspace definir `TARGET_LIST_NAME` para `"Show"`, o Recall inalterado usa **Show**. Descomentário `set TARGET_LIST_NAME to ""` para forçar a lista atual. Sem um cancelamento workspace, ambos os casos usam a lista atual.

O perfil opcional do desenvolvedor tem o formulário `{wsID, {{"LEVEL_POPUP", false}}}`. Forneça o ID capturado real. Um valor incompatível pode levantar um erro. Não há nenhuma verificação geral do Memo em cada GO.

Mantenha as Notas de configuração distintas dos metadados do script e do estado, tais como os campos de restauração usados pelo [Move to Cut List](/Qlab-Scripts/pt/docs/Move-to-Cut-List/).
