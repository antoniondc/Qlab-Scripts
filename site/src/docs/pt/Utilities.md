[Início](/Qlab-Scripts/pt/docs/Home/) › [Sumário](/Qlab-Scripts/pt/) › Desenvolvimento

# 📦 AppleScript Utilities

Biblioteca AppleScript compartilhada · **1.23.1** · Instalado no `~/Library/Script Libraries/Qlab/Applescript Utilities.scpt`.

| Chamada | Utilização |
|---|---|
| `requireLibraryVersion(requiredVersion)` | Verifique o mínimo antes da expedição |
| `libraryFile(relativeSubPath)` | Resolver um caminho separado por dois pontos, domínio do usuário primeiro, domínio local segundo |
| `getScriptFromLibrary(relativeSubPath)` | Load o script compilado |
| `validateDependencies(requiredPaths)` | Recolha os caminhos relativos em falta |
| `runRecall(relativeSubPath)` | Capturar contexto, carregar o alvo e despacho |
| `runLinked(targetScript, ctx)` | Passar o contexto e a biblioteca compartilhada para um script infantil |
| `beginExecution(majorVersion, needsWorkspace, modeSwitch)` | Devolver o contexto ou parar quando bloqueado pela política |
| `validateWorkspaceContext(ctx)` | Verifique se o workspace ainda está disponível |
| `workspaceDefault(fieldName, fallbackValue)` | Resolver um retrocesso dactilografado |
| `getStandardScriptMetadataFromFile(aFile)` | Leia os metadados usados durante a importação |

As posições de contexto são ID de aplicação, workspace ID e referência workspace. Um chamador que conhece o workspace original pode fornecer `ORIGIN_WORKSPACE_ID` antes do envio. Evite IDs codificados em arquivos reutilizáveis.

Preferir os manipuladores `init…Config()` relevantes sobre o ponto de entrada de compatibilidade `initGlobals()`. Ver [Default values](/Qlab-Scripts/pt/docs/Configuration/), [Arquitetura](/Qlab-Scripts/pt/docs/Architecture/) e [source](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Applescript%20Utilities.applescript).


## Configuração da inicialização

O Startup Scripts usa o `TARGET_LIST_NAME` para o Memo de configuração. Se o chamador também fornece o apelido legado `STARTUP_LIST_NAME`, o `TARGET_LIST_NAME` tem precedência.
