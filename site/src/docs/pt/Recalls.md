[Início](/Qlab-Scripts/pt/docs/Home/) › [Todos os guias](/Qlab-Scripts/pt/) › Recall Scripts

# 🔗 Scripts de Recall

A **Recall** é um QLab Script Cue que armazena um preset no seu workspace. Quando você aciona, passa essas configurações para um script instalado no Mac. Por exemplo, **Add Cue - Fade In** e **Add Cue - Fade Out** ambos os uso **Add Cue**, com diferentes níveis e configurações de parada.

## 🚀 Início rápido

**Seleção** — Para editar as configurações, selecione o Recall. Para executá-lo, selecione a cue de destino.

1. Abra uma cópia de ensaio salva em Edit Mode. [Install the scripts and import a Recall](/Qlab-Scripts/pt/docs/Installation/#recalls-incorporados-no-qlab) se necessário.
2. Selecione **Add Cue - Fade Out** e abrir o **Script** tab no Inspector. Encontrar o `set FADE_DURATION to 6`.
3. Atribua um [keyboard trigger](/Qlab-Scripts/pt/docs/Templates/#atalhos-de-teclado-e-gatilhos) ao Recall. Selecione uma cue de áudio com um alvo de arquivo válido.
4. Pressione o atalho enquanto a cue de áudio está selecionado. Aceite os seis segundos sugeridos e inspecione o novo Fade.

**Resultado esperado**

O novo Fade visa a cue de áudio. Sua duração é de seis segundos, sua configuração master é -120 dB e **Stop target when done** está ativado. Verifique o modo Fade antes da reprodução. A criação do Fade não inicia o áudio.

![A Recall selected in QLab with its source visible in the Script tab](/Qlab-Scripts/wiki/Imagens/DEMO/07-script.png)

## Como funciona

O workspace mantém o Recall incorporado e seu gatilho. O Mac fornece o script instalado e AppleScript Utilities. Ao mover um show para outro Mac, instale a biblioteca correspondente lá e teste o atalho em uma cópia de ensaio.

Encontrar o presets disponível em cada [script reference page](/Qlab-Scripts/pt/docs/Scripts/). **Presets de Recall** A tabela liga cada nome à sua origem. Compare- a com a cópia no seu workspace se um atalho se comportar de forma diferente do esperado.

## Personalizar um preset

### 🧪 Fazer um Fade Out de dez segundos

1. Duplique **Add Cue - Fade Out** no workspace de ensaio. Nomeie a cópia **Fade Out - 10 seconds** e dar-lhe um atalho diferente.
2. Abra as cópias **Script** tab. Substitua o `set FADE_DURATION to 6` pela primeira linha abaixo. Encontre a linha `FADE_MODE` comentada e substitua-a pela segunda linha para definir um destino absoluto.

```applescript
set FADE_DURATION to 10
set FADE_MODE to "absolute"
```

3. Mantenha as outras tarefas e a chamada da biblioteca intacta. Compile a cópia e salve o workspace.
4. Selecione o mesmo cue de áudio e ative o novo atalho. Aceite a duração sugerida. Verifique se há um Fade absoluto de dez segundos para - 120 dB com **Stop target when done** ativado.

O Recall original ainda deve sugerir seis segundos. Se você deixar o `FADE_MODE` comentado, o novo Fade mantém o modo do modelo workspace.

![Recall settings above the call to the installed script](/Qlab-Scripts/wiki/Imagens/Guia%20Recall/EN/02-recall-template.png)

### Escolha uma lista de destino

Em uma cópia de **Add Cue - Start**, encontre a configuração de destino comentada. Remova o `--` principal e use o nome exato de uma lista existente.

```applescript
set TARGET_LIST_NAME to "Show"
set CREATE_LIST_IF_MISSING to false
set ADD_CUE_POPUP to false
```

Compila a cópia e aciona- a com uma mídia cue selecionada em outra lista. O Start cue deve aparecer em **Show** e alvo da mídia selecionada. Um destino em falta para a operação. Use o `set TARGET_LIST_NAME to ""` para forçar a lista atual. Comentando a atribuição permite que um padrão workspace faça efeito.

## Edit Mode e Show Mode

Verifique o modo de execução na página de referência do script antes de atribuir um atalho ao vivo.

| Modo | O que esperar |
|---|---|
| Apenas para Edit Mode | Use o Recall enquanto programa. **Add Cue - Fade Out** é um exemplo. |
| Edit Mode ou Show Mode | O Recall pode ser executado em qualquer um dos modos. Teste o seu efeito antes de usá-lo durante um desempenho. |
| Conforme a configuração do workspace | O Recall deixa a decisão do modo para as configurações de execução compartilhada. |

Para restringir uma cópia ao Edit Mode, procure o `global SHOW_NOTIFICATIONS, EDIT_ONLY` e habilite o `set EDIT_ONLY to true` abaixo dele. Uma política de execução explícita pode substituir esta opção. Teste a cópia em ambos os modos. O [Show Mode](/Qlab-Scripts/pt/docs/Show-Mode/) tem uma verificação separada para que você possa sempre voltar a editar.

## Matriz de áudio

Use o [Set Level](/Qlab-Scripts/pt/docs/Set-Level/) para alterar o ganho diretamente. Use o [Add Cue](/Qlab-Scripts/pt/docs/Add-Cue/) para criar um Fade que muda o ganho durante a reprodução.

### 🧪 Baixar a cue master em 2,5 dB

Mude as saídas para o teste. Numa cópia de **Set level delta**, substitua as configurações existentes por esses valores.

```applescript
set LEVEL_MATRIX_LIST to {{0, 0}}
set LEVEL_DB to -2.5
set RELATIVE_MODE to true
set LEVEL_POPUP to false
```

Compile a cópia. Selecione uma cue de áudio com o seu master a −10 dB e desencadeie a cópia uma vez. O master deve ler −12,5 dB. Reset para −10 dB antes de comparar os dois modos.

| Configuração | Efeito | Resultado |
|---|---|---|
| `RELATIVE_MODE` definido para `true` | Subtrair 2,5 dB | −12,5 dB |
| `RELATIVE_MODE` definido para `false` | Substituir o nível por −2,5 dB | −2,5 dB |

> [!WARNING]
> Neste exemplo, o ajuste absoluto aumenta o master em 7,5 dB. Confira o resultado antes de liberar as saídas.

`{{0, 0}}` aborda o master. Para alterar os dois primeiros níveis de entrada juntos, use `{{1, 0}, {2, 0}}` em uma cue com ambas as entradas. Verifique as dimensões patch e matriz primeiro. Para um Fade, use `FADE_MODE` em vez de `RELATIVE_MODE`.

## Proteja suas alterações

Mantenha uma cópia do código Recall personalizado antes de substituir o presets. No QLab 5, reveja as diferenças no Manager antes de usar **Update All**. **Protect** aplica-se ao caminho Recall em workspaces. Em QLab 4, compare o código incorporado com o preset instalado e reaplique manualmente suas alterações.

## Solução de problemas

| Sintomas | O que verificar |
|---|---|
| O atalho cria uma cue no lugar errado | Verifique a cue, o nome do destino e a janela de destino selecionados. |
| Uma nova configuração não tem efeito | Verifique se existe um `--` inicial ou uma atribuição posterior para a mesma variável. Compile a cópia correta e verifique seu atalho. |
| O Recall funciona em outro Mac | Verifique a versão instalada do QLab, biblioteca e helpers necessários neste Mac. |
| O Recall pára de funcionar no Show Mode | Verifique primeiro o modo do preset. Ensaie quaisquer alterações antes de usar o atalho ao vivo. |

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Atualizar um show](/Qlab-Scripts/pt/docs/Installation/#atualizar-um-show) · [Recuperação e solução de problemas](/Qlab-Scripts/pt/docs/Recovery/)
