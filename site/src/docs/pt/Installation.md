[Início](/Qlab-Scripts/pt/docs/Home/) › [Todos os guias](/Qlab-Scripts/pt/)

# 📥 Instalação e atualizações

**Instalar a biblioteca** coloca os scripts neste Mac. **Importar um Recall** adiciona uma Script Cue ao workspace. Para o [primeiro exercício](/Qlab-Scripts/pt/docs/Quick-Start/), basta o **Add Cue - Fade Out**. Confira se o template já inclui esse Recall antes de importá-lo.

## Antes de instalar

- Instale a versão do QLab que pretende usar e confira se a configuração permite executar Script Cues.
- Mantenha a pasta completa do projeto em conjunto, incluindo `Scripts`, `Tools` e `Templates`.
- Conecte o Mac à internet durante a configuração inicial. O Manager baixa Python, FFmpeg e FFprobe mesmo com **Local Folder**.
- Abra **QLab Advanced Scripts Manager** em `Tools`.

## Instalar a biblioteca

1. Abra **Settings**. Selecione **GitHub** e atualize a lista de branches e tags ou use **Local Folder** e indique a pasta completa do projeto. A instalação local inclui alterações ainda sem commit.
2. Confira **Package version** e ative **Include Recall Scripts**. Se a detecção automática escolher a versão errada, selecione-a manualmente.
3. Selecione **Overview → Install / Update**. Revise **Compilation** e **Dependencies** no [plano de atualização](#ler-o-plano-de-atualização).
4. Encerre as gravações do Show Logger e evite executar scripts durante a atualização. Selecione **Apply Reviewed Update → Apply** e depois **Refresh status**.

Se usar o QLab 4 e o 5, repita a instalação para a outra versão. A biblioteca separa os scripts em `V4` e `V5` e compartilha Utilities e os arquivos de origem dos Recalls.

<details>
<summary>Veja Overview, Settings e o plano de atualização</summary>

![Manager Overview with library status and Install / Update](/Qlab-Scripts/wiki/Imagens/Manager%20print/EN/01-overview.png)

![Manager settings for source, QLab version and Recalls](/Qlab-Scripts/wiki/Imagens/Manager%20print/EN/04-settings.png)

![Manager update plan with proposed library changes](/Qlab-Scripts/wiki/Imagens/Manager%20print/EN/02-plano.png)

</details>

**Próximo passo** · [Importe o primeiro Recall](#recalls-incorporados-no-qlab) ou [crie um workspace a partir de um modelo](/Qlab-Scripts/pt/docs/Templates/).

## Ler o plano de atualização

Confira quais arquivos vão mudar. Resolva conflitos e falhas de compilação antes de usar os novos scripts.

<details>
<summary>O que significa cada estado</summary>

| Status | O que acontece ao escolher Apply |
|---|---|
| NEW | Instalar o novo item |
| UPDATE | Substituir a cópia gerenciada não modificada |
| UNCHANGED | Reutilizar o item existente |
| ADOPT | Registrar uma cópia idêntica não gerida |
| LEGACY | Preservar, a menos que escolha explicitamente **Adopt legacy…**, que permite a substituição |
| CONFLICT | Manter o arquivo gerenciado localmente modificado |
| ARCHIVE | Remove da biblioteca ativa o item descontinuado após verificação. Preserva a cópia anterior no backup da operação e limpa registros obsoletos de itens ausentes. |
| RETIRED | Preservar outros arquivos gerenciados que estejam ausentes da fonte selecionada. |
| EXCLUDED | Mantém os Recalls instalados anteriormente que ficaram de fora desta atualização. |
| COMPILE_FAILED | Preserva a cópia anterior, se houver. Se o script for novo, ele não será instalado. |

Confira **Compilation** e **Dependencies** antes de aplicar um resultado parcial. Um novo script pode precisar de uma biblioteca mais recente. Corrija as dependências, atualize a cópia local e prepare o plano novamente.

Escolha **Keep staged** para revisar ou **Discard plan** para recomeçar. Se a biblioteca mudar após a preparação, gere outro plano. Veja como [atualizar um show](/Qlab-Scripts/pt/docs/Installation/#atualizar-um-show).

O arquivamento automático abrange o aplicativo e o script AutoSave da V5, o Recall antigo `Audio convertion` e o alias `Route cues to template` do QLab 5. Os dois últimos exigem que o plano inclua seus substitutos. Arquivos modificados são protegidos. Para rever as classificações de um plano salvo, descarte-o e prepare outro.

</details>

## Atualizar um show

Salve uma cópia do workspace antes de começar. A atualização da biblioteca pode alterar o comportamento de um Recall mesmo que as configurações incorporadas permaneçam iguais.

### Biblioteca neste Mac

Repita as [etapas de instalação](#instalar-a-biblioteca) com um plano novo. Confira a versão do QLab e teste um Recall conhecido na cópia.

### Recalls incorporados no QLab

1. Abra uma cópia de ensaio salva, pare as cues em execução e entre em Edit Mode. Selecione a cue list de destino.
2. No Manager, selecione **Workspace → Review Recalls**. Confira o nome do workspace e visualize o preset.
3. Para o primeiro exercício, localize **Add Cue - Fade Out**. Se já existir, confira o conteúdo sem duplicá-lo. Caso contrário, selecione **Import preset…**.
4. Confira a Script Cue no QLab e salve o workspace. [Defina um atalho](/Qlab-Scripts/pt/docs/Templates/#atalhos-de-teclado-e-gatilhos) e [teste seu primeiro Fade](/Qlab-Scripts/pt/docs/Quick-Start/).

Se a revisão do workspace estiver indisponível, compare o código incorporado com o arquivo do Recall instalado e reaplique as configurações personalizadas manualmente. No QLab 4, confira **Run in separate process** no Inspector.

![Workspace review of embedded Recalls](/Qlab-Scripts/wiki/Imagens/Manager%20print/EN/03-workspace.png)

### Revisar presets existentes

> [!WARNING]
> **Update All** substitui o código incorporado elegível, inclusive as configurações personalizadas. Salve uma cópia das alterações antes de continuar.

| Resultado | Decisão |
|---|---|
| Matching | Manter o código atual |
| UPDATE | Comparar com a fonte anterior verificada |
| REVIEW | Inspecione códigos diferentes, especialmente parâmetros personalizados |
| New Recall preset | Visualize e importe individualmente ou use Import New. |
| Other | Gerencie separadamente as Script Cues sem relação com a biblioteca. |


**Ignore** vale até a próxima verificação. **Protect** impede importações e atualizações e acompanha o caminho relativo do Recall nos diferentes workspaces. Gerencie essa proteção em **Settings → Protected Recalls**.

Mantenha suas anotações em Notes fora do bloco de metadados iniciado por `SCRIPT_VERSION`. Consulte o registro da operação para localizar backups do código e de Notes. Se um lote for interrompido, as alterações anteriores podem permanecer. Revise as cues afetadas, faça uma nova verificação e salve manualmente.

[Recuperação e solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Guia do Manager](/Qlab-Scripts/pt/docs/Manager/)
