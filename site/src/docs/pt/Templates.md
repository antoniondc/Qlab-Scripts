[Início](/Qlab-Scripts/pt/docs/Home/) › [Todos os guias](/Qlab-Scripts/pt/)

# 📄 Modelos de workspace

Iniciando um novo show? Escolha um modelo para sua versão do QLab. Para um show já em andamento, o [review its embedded Recalls](/Qlab-Scripts/pt/docs/Installation/#recalls-incorporados-no-qlab). Instalar um modelo deixa o workspaces existente inalterado.

## Escolha um ponto de partida

| QLab | Modelo padrão | Modelo livre |
|---|---|---|
| 4 | `Default v4` | `Default v4_Free` |
| 5 | `Default v5` | `Default v5_Free` |

Para o [Início rápido](/Qlab-Scripts/pt/docs/Quick-Start/), escolha **Default v4** ou **Default v5**. Ambos incluem **Add Cue - Fade Out**. Os fornecidos **Free** os modelos omitem este preset.

## Configurar uma cópia de ensaio

1. [Install the matching package](/Qlab-Scripts/pt/docs/Installation/) e criar um novo workspace a partir do modelo.
2. Salve- o com um novo nome. Mantenha as saídas mudas enquanto verifica o patches, os alvos de mídia, os tipos de cue disponíveis e as ações workspace- open.
3. Procurar **Add Cue - Fade Out** e verifique o gatilho antes de atribuir outro. Teste [routing templates](/Qlab-Scripts/pt/docs/Apply-Cue-Template/) separadamente.

![Cue lists and Recall Script Cues in a QLab template](/Qlab-Scripts/wiki/Imagens/Guia%20Recall/EN/01-cue-lists.png)

<details>
<summary>Onde o Manager encontra e instala modelos</summary>

O Manager está no `Templates` ao lado do `Scripts`. Verifica os arquivos no nível superior da versão QLab selecionada, pelo que uma pasta local pode incluir workspaces adicional. Reveja o plano antes de o aplicar.

O destino é `~/Library/Application Support/QLab/Templates/`. QLab 4 arquivos retêm `.qlab4`. Válido QLab 5 workspaces são instalados como arquivos `.qlab5template`. Manager preserva modelos QLab 4 existentes e atualiza QLab 5 cópias apenas quando ele pode verificar que a cópia gerenciada está inalterada.

</details>

## Atalhos de teclado e gatilhos

![Add Cue - Fade Out with Control + Option + F assigned in Triggers](/Qlab-Scripts/wiki/Imagens/DEMO/06-hotkey.png)

1. Selecione **Add Cue - Fade Out**. Abra **Triggers** no Inspector. Se um hotkey já estiver atribuído, note- o. Caso contrário, ative **Hotkey Trigger** e gravar uma combinação não utilizada.
2. Selecione um teste cue de áudio como **DEMO**. Em Edit Mode, pressione o atalho uma vez e aceite seis segundos. Verifique se exatamente um Fade aparece e alvos **DEMO**.
3. Salve o workspace. Se você usar várias listas, repita o teste em outra cue de áudio e verifique seu alvo. Verifique o playhead separadamente se ele segue a seleção.

Se um atalho alternar as cue lists, escolha outra combinação em **Triggers**. Na DEMO workspace, F6 também selecionou a sexta lista. **Control + Option + F** Em vez disso.

Evite atribuir a tecla GO nativa a um Recall que envia GO, a menos que tenha removido explicitamente a ação concorrente. Para MIDI, OSC ou Start cue, teste o mesmo Script Cue em isolamento antes de adicionar outro gatilho.

Mantenha uma folha de operador com a combinação, nome da cue, seleção pretendida e [mode](/Qlab-Scripts/pt/docs/Recalls/#edit-mode-e-show-mode). Atalhos pertencem ao workspace. Instalar a biblioteca sozinho não os vincula.

[Check the Fade settings](/Qlab-Scripts/pt/docs/Quick-Start/) · [Troubleshoot a shortcut](/Qlab-Scripts/pt/docs/Recovery/#solução-de-problemas)
