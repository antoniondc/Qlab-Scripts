[Início](/Qlab-Scripts/pt/docs/Home/) › [Todos os guias](/Qlab-Scripts/pt/)

# 🛟 Recuperação e solução de problemas

**Start com a última alteração.** Se um preset parou de funcionar, inspecione a Script Cue no workspace. Se várias apresentações falharem no mesmo Mac, verifique a biblioteca instalada.

## Solução de problemas

| Sintomas | Verifique primeiro |
|---|---|
| Um atalho não faz nada | Verifique o [trigger](/Qlab-Scripts/pt/docs/Templates/#atalhos-de-teclado-e-gatilhos), seleção, frente workspace e [execution mode](/Qlab-Scripts/pt/docs/Recalls/#edit-mode-e-show-mode). |
| Um Recall não pode carregar um script | Em **Overview**, verifique a versão instalada e [compilation results](/Qlab-Scripts/pt/docs/Installation/#ler-o-plano-de-atualização). Verifique a ação sob `~/Library/Script Libraries/Qlab/V4/` ou `V5/`. |
| Uma Script Cue está quebrado | Compile-o no Inspector. Verifique o erro relatado, permissões, dependências e **Run in separate process**. |
| Revisãos Recalls não consegue encontrar o workspace | Salve o workspace, traga- o para a frente no Edit Mode e selecione a lista de destino. Execute o [Review Recalls](/Qlab-Scripts/pt/docs/Installation/#recalls-incorporados-no-qlab) novamente. |
| Falta a importação de arquivos | Ativar **Show Import Files in Workspace** em Settings. |
| As alterações cue erradas | Verifique a seleção, a cadeia de destino, o nome da lista e a posição playhead. |
| Outro Mac comporta-se de forma diferente | Compare as versões QLab, Utilities, ações instaladas, permissões, patches e caminhos de mídia. Verifique se uma biblioteca de usuários mais antiga tem precedência sobre a cópia do sistema. |

### O Fade visa a cue errado

No [Início rápido](/Qlab-Scripts/pt/docs/Quick-Start/), **DEMO** é a cue de áudio e **Add Cue - Fade Out** é o atalho que você aciona. Selecione **DEMO** sozinho e pressione o atalho uma vez. Inspecione o novo alvo do Fade antes da reprodução. Se você selecionou uma cue Start em vez disso, o [Add Cue](/Qlab-Scripts/pt/docs/Add-Cue/) normalmente segue seu alvo.

## Recuperar um workspace

- **Um preset perdeu suas configurações.** Abra o log da operação em Manager. Siga o caminho backup e compare o código-fonte salvo e Notas para esse ID cue com o sua Script Cue atual.
- **Uma importação parou a meio caminho.** Verifique a última tentativa cue e as cues já criado. Refaça a pesquisa antes de tentar novamente para evitar duplicações. Se necessário, retorne à cópia de ensaio gravada.

Um workspace backup contém o último estado salvo. Mantenha cópias separadas de mídia e quaisquer alterações não salvas.

## Restaurar a biblioteca instalada

1. Sair do QLab. No Manager, abrir **Settings → Restore Latest**.
2. Se o Manager recusar a restauração, preserve as suas edições mais recentes. Use o caminho do backup no relatório para comparar arquivos individuais.
3. Reabra uma cópia de ensaio e teste um Recall familiar.

A Restauração Última aplica-se à última transação completa da biblioteca e requer que a biblioteca fique inalterada desde então. Deixa os Recalls incorporado e os modelos sozinhos.

## Remover a biblioteca

> [!WARNING]
> **Uninstall All…** abrange as duas versões do QLab e os scripts compartilhados.

Sair do QLab, abrir **Settings → Uninstall All…** e reveja a visualização antes de confirmar. O Manager preserva arquivos modificados e não gerenciados. Mantenha o tempo de execução baixado se outros scripts ou backups ainda dependerem dele.

[Review an update](/Qlab-Scripts/pt/docs/Installation/#atualizar-um-show) · [Report a reproducible issue](/Qlab-Scripts/pt/docs/Contributing/)
