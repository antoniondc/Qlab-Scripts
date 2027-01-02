[Início](/Qlab-Scripts/pt/docs/Home/) › [Sumário](/Qlab-Scripts/pt/) › Desenvolvimento

# 🧰 Criar o primeiro script

Construir um contador de seleção somente de leitura no [seu fork](/Qlab-Scripts/pt/docs/Contributing/). Comece com uma cópia do QLab 5 **Jump to End** fonte em `Scripts/V5/View` e salvar sua cópia em `Scripts/V5/Tools/Count Selection.applescript`.

1. **Before running anything**, remova o corpo de reprodução. Mantenha o carregador atual, verificação de versão, global, `beginExecution(5, true, false)` guarda e atribuição de `QS_WORKSPACE`. Manter manipuladores necessários.
2. Atualizar o [metadata and credits](/Qlab-Scripts/pt/docs/Coding-Standards/). Declare apenas as dependências usadas por esta implementação. Substitua a ação pelo bloco seguinte.

```applescript
tell application id "com.figure53.QLab.5" to tell QS_WORKSPACE
    set selectionCount to count of (selected as list)
end tell
display notification (selectionCount as text) & " selected" with title "Count Selection"
```

3. Compilar de **Manager → Local Folder**. Confirme que o plano QLab 5 inclui `Tools/Count Selection.scpt` no plano e verifique o resultado com zero, um e vários cues selecionadas. Verifique se a contagem corresponde à seleção e que nenhum cue começa ou muda.
4. [Criar um Recall](/Qlab-Scripts/pt/docs/Creating-a-Recall/) chamando `Tools:Count Selection.scpt`. Teste com dois workspaces. Documente a implementação QLab 5 apenas até que outro major tenha sua própria versão testada.

O bloco é um exemplo de integração. Requer o contexto e o carregador circundantes.
