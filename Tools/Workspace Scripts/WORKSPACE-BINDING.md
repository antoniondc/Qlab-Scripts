# Vínculo dos scripts ao workspace

Atualize Utilities 1.9.0, a pasta da versão escolhida e os Recalls em conjunto. Use uma cópia salva para testar. A instalação da biblioteca não muda os scripts já embutidos em cues. Confira o relatório de compilação antes de aplicar, pois o Manager pode manter versões antigas quando há falhas.

## Como o destino é escolhido

- Um Recall com `QS_TARGET_ID` preenchido exige exatamente um workspace com aquele ID na versão correta. O importador Workspace Import preenche o ID ao importar os fontes da suíte. Os carregadores de compilados também passam o ID aos scripts compatíveis.
- Sem ID, só um workspace aberto é aceito na versão de destino. O exportador CSV oferece escolha por nome e ID. Um script executado diretamente usa `qsExpectedID`. Para obter o ID no Editor de Scripts com uma única sessão aberta, use `tell application id "com.figure53.QLab.5" to get unique id of every workspace` e troque o 5 por 4 quando necessário.
- Com as duas versões abertas e sem identificação do aplicativo chamador, configure um ID explícito. O importador compartilhado usa a versão que o macOS resolve para QLab. Feche a outra versão antes de importar.
- O ID acompanha a execução. Uma troca de foco pode deixar o script trabalhando no projeto original. Não há reversão automática das ações já aplicadas. Os fluxos Automator de AutoSave exigem uma única sessão por execução.
- Ao duplicar um projeto, confira os IDs e refaça o vínculo nos Recalls da cópia. O Manager trata fontes personalizadas como alterações locais. Scripts antigos, scripts de terceiros e outros aplicativos controlados por teclado não recebem a mesma garantia.
- O controle de Spotify compila a parte específica do player ao usá-lo. Teste com o aplicativo instalado antes de usar no show.

## Validação em ensaio

1. Execute `python3 Tests/workspace_binding.py`. Os testes não operam o QLab.
2. Compile com a versão nativa de destino. Instale em ambiente de ensaio e importe um Recall de Set Color no projeto A. Confira QS_TARGET_ID antes de executar.
3. Abra B com o mesmo nome e outra cor. Com B em primeiro plano, execute o Recall de A. Somente A pode mudar. Repita trocando o foco durante um diálogo.
4. Feche A e tente o mesmo código em B. O comando deve parar. Teste também dois projetos sem ID configurado, seleção vazia e EDIT_ONLY em Show Mode.
5. Teste Add Cue com Set Level, normalização com conversão, CSV, backup e Save New Version. Nenhuma janela alheia deve ser fechada. Verifique a saída no disco.
6. Repita no QLab 4 e 5. Valide ações de transporte apenas em sessão isolada, sem saídas conectadas ao palco.
