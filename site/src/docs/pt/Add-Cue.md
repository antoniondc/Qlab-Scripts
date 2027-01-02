[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Add Cue

Crie uma cue a partir da seleção atual. Use **Add Cue** para escolher o tipo ou execute um preset se já souber qual cue deseja criar.

## 🚀 Início rápido

**Seleção** — Uma ou mais cues de qualquer tipo. Se a nova cue exigir um alvo, selecione uma cue compatível. Para criar um Group, selecione cues com o mesmo pai.

> [!IMPORTANT]
> Confira o alvo antes de executar uma nova cue. Uma cue Start pode apontar para uma mídia em outra lista.

1. Em Edit Mode, abra a lista de destino e selecione as cues.
2. Execute **Add Cue** e escolha um tipo de cue, ou use um preset dedicado para pular o selecionador de tipo.
3. Responda às solicitações na tela. Verifique as novas cues na lista e confira os alvos no Inspector.

**Resultado esperado**

Com o destino padrão, as novas cues aparecem na lista atual. A maioria dos presets cria uma cue para cada cue selecionada. **Add Cue - Group** cria um Group com toda a seleção.

![Creating a cue in QLab](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Add%20Cue.gif)

## Como funciona

Quando uma cue selecionada já aponta para outra cue, o Add Cue normalmente usa esse alvo primeiro. Caso contrário, usa o próprio cue selecionada. Defina o `USE_DIRECT_SELECTION_TARGET` para `true` para atingir directamente a cue. Para os tipos de cue que necessitam de um arquivo, dispositivo ou mensagem, termine a configuração da nova cue no Inspector.

## 🧪 Exemplos e configuração

Em uma duplicata workspace, [copie o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) e abrir o seu **Script** aba no Inspector. Edite as linhas correspondentes acima da chamada da biblioteca. Remova o `--` principal para habilitar uma configuração comentada. Compile a cópia e depois teste- a no Edit Mode. A cópia substitui os padrões da biblioteca.

### Criar controles de reprodução em uma lista de exibição separada

Suponha que a sua mídia vive em uma lista e você quer o Start cues em outra. Crie uma lista chamada **Show** e dar-lhe um nome único. **Add Cue - Start**, use estas configurações.

```applescript
set CUE_TYPE to "start"
set TARGET_LIST_NAME to "Show"
set CREATE_LIST_IF_MISSING to false
set ADD_CUE_POPUP to false
set APPEND_TARGET_TO_NAME to true
```

Selecione duas cues Audio e um Video cue na lista de mídia. Ativar a cópia. **Show**, procure por três Start cues com os nomes dos seus alvos. Verifique cada alvo no Inspector. Para criar paragens de correspondência, aplique as mesmas configurações de destino para **Add Cue - Stop** e selecione as cues original novamente.

Se **Show** Está faltando, esta configuração para em vez de criar uma lista. Defina `CREATE_LIST_IF_MISSING` para `true` para criá-la automaticamente. Para escolher uma lista de cada vez, defina `ADD_CUE_POPUP` para `true`. Para ficar na lista atual, deixe o popup desligado e defina `TARGET_LIST_NAME` para `""`.

### Fade para fora da música ao longo de dez segundos de uma cue Start

Em uma cópia de **Add Cue - Fade Out**, mude os segundos sugeridos para dez. Defina o Fade para atingir um nível absoluto de -120 dB no master e pare a reprodução quando terminar.

```applescript
set USE_DIRECT_SELECTION_TARGET to false
set LEVEL_MATRIX_LIST to {{0, 0}}
set FADE_DURATION to 10
set FADE_MODE to "absolute"
set LEVEL_DB to -120
set FADE_STOP_TARGET to true
set FADE_POPUP to "off"
```

Selecione o Start cue que aponta para **Opening music** e acionar a cópia. Com o alvo direto desligado, o Fade segue o alvo do Start cue. No Fade Inspector, verificar o alvo Audio, duração de dez segundos, nível master absoluto e **Stop target when done**.

- **Start** → alvos Audio · Música de abertura
- **Fade Out · 10 seconds** → alvos Audio · Música de abertura

Para escolher as configurações de cada vez, mude `FADE_POPUP` para `"advanced"`. Com **Add Cue - Fade**, deixe a duração ou o nível em branco para manter o valor do modelo. Entrando em zero escreve 0 dB. Escolha **Workspace default** para herdar o modo ou parar a configuração.

Um nível negativo produz um nome FadeOut. Zero ou superior produz FadeIn. Com a parada ativada, `Q001 - Opening` torna-se `Q001 - FadeOut and Stop - Opening`.

### Adicionar uma nota, atraso ou comando MIDI

Selecione uma cue e acione **Add Cue**. Escolha **Memo** e digite uma nota de ensaio no Inspector. Para um atraso, escolha **Wait** e definir a duração. Para um comando de console, escolha **MIDI** e configure a mensagem. Use o Recall dedicado correspondente para ignorar o tipo de selecionador da próxima vez.

### Nomeia um Group como você o cria

Em **Add Cue - Group**, mantenha `set GROUP_POPUP to true`. Selecione cues com o mesmo pai, ative o Recall e digite **Scene 1**. Verifique aquele Group chamado **Scene 1** contém a seleção. Defina o `GROUP_POPUP` para `false` numa cópia para ignorar a mensagem.

> [!TIP]
> Se o template associa `1` a Start, `7` a Fade e `0` a Group, use esses atalhos para criar cues diretamente. Confira seu [template](/Qlab-Scripts/pt/docs/Templates/) antes de usar os atalhos.

<details>
<summary><strong>Outras configurações paras novas cues</strong></summary>

| Chave | Padrão | Finalidade |
|---|---|---|
| `SHOW_NOTIFICATIONS` | `true` | Mostrar os avisos de conclusão |
| `SKIP_IF_DISARMED` | `false` | Saltar as cues desarmado no QLab 5 |
| `SET_CUE_ARMED` | `true` | Armar as novas cues |
| `SET_CUE_AUTOLOAD` | `false` | Ativar o carregamento automático |
| `SET_CUE_FLAGGED` | `false` | Bandeiras novas cues |
| `SET_CUE_CONTINUE` | `"do_not_continue"` | Usar do_ not_ continue, auto_ continue ou auto_ follow |

</details>

## 🔗 Presets de Recall

**Modo de execução** — Todos os 28 Recalls rodam apenas em Edit Mode.

Cada Recall cria uma cue. A coluna de propósito descreve o que a nova cue faz. Selecione um nome Recall para abrir sua fonte.

| Recall | Finalidade | Configurações predefinidas |
|---|---|---|
| [Add Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue.applescript) | Escolha o tipo de cue ao executar o Recall. | Interativa |
| [Add Cue - Arm](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Arm.applescript) | Armar um alvo da cue. | `CUE_TYPE="arm"` |
| [Add Cue - Audio](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Audio.applescript) | Reproduz um arquivo de áudio. | `CUE_TYPE="audio"` |
| [Add Cue - Camera](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Camera.applescript) | Mostra uma alimentação da câmara. | `CUE_TYPE="camera"` |
| [Add Cue - Devamp](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Devamp.applescript) | Sai de uma secção de loops. | `CUE_TYPE="devamp"` |
| [Add Cue - Disarm](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Disarm.applescript) | Desarme um alvo da cue. | `CUE_TYPE="disarm"` |
| [Add Cue - Fade](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Fade.applescript) | Fade um alvo usando o modelo e sua entrada. | `CUE_TYPE="fade"` |
| [Add Cue - Fade In](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Fade%20In.applescript) | Sugerir um fade de seis segundos para 0 dB. | `CUE_TYPE="fade"`<br>`LEVEL_DB=0`<br>`LEVEL_MATRIX_LIST={{0,0}}`<br>`FADE_DURATION=6` |
| [Add Cue - Fade Out](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Fade%20Out.applescript) | Sugerir um fade de seis segundos para -120 dB e parar o alvo. | `CUE_TYPE="fade"`<br>`LEVEL_DB=-120`<br>`LEVEL_MATRIX_LIST={{0,0}}`<br>`FADE_DURATION=6`<br>`FADE_STOP_TARGET=true` |
| [Add Cue - GoTo](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20GoTo.applescript) | Mova o playhead para um alvo da cue. | `CUE_TYPE="goto"` |
| [Add Cue - Group](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Group.applescript) | Repartir as cues selecionado num Group. | `CUE_TYPE="group"`<br>`GROUP_POPUP=true` |
| [Add Cue - Light](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Light.applescript) | Controle de iluminação. | `CUE_TYPE="light"` |
| [Add Cue - Load](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Load.applescript) | Load um alvo da cue. | `CUE_TYPE="load"` |
| [Add Cue - MIDI](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20MIDI.applescript) | Envie uma mensagem MIDI. | `CUE_TYPE="MIDI"` |
| [Add Cue - MIDI File](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20MIDI%20File.applescript) | Reproduz um arquivo MIDI. | `CUE_TYPE="MIDI File"` |
| [Add Cue - Memo](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Memo.applescript) | Adicione uma nota à lista de cues. | `CUE_TYPE="memo"` |
| [Add Cue - Mic](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Mic.applescript) | Route uma entrada de áudio ao vivo. | `CUE_TYPE="mic"` |
| [Add Cue - Network](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Network.applescript) | Enviar uma mensagem de rede. | `CUE_TYPE="network"` |
| [Add Cue - Pause](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Pause.applescript) | Pause um alvo da cue. | `CUE_TYPE="pause"` |
| [Add Cue - Reset](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Reset.applescript) | Reset um alvo da cue. | `CUE_TYPE="reset"` |
| [Add Cue - Script](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Script.applescript) | Faz um AppleScript. | `CUE_TYPE="script"` |
| [Add Cue - Start](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Start.applescript) | Start um alvo da cue. | `CUE_TYPE="start"` |
| [Add Cue - Stop](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Stop.applescript) | Stop um alvo da cue. | `CUE_TYPE="stop"` |
| [Add Cue - Target](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Target.applescript) | Mude o alvo de outra cue. | `CUE_TYPE="target"` |
| [Add Cue - Text](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Text.applescript) | Mostra o texto. | `CUE_TYPE="text"` |
| [Add Cue - Timecode](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Timecode.applescript) | Gerar o código de tempo. | `CUE_TYPE="timecode"` |
| [Add Cue - Video](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Video.applescript) | Reproduza um vídeo ou mostre uma imagem. | `CUE_TYPE="video"` |
| [Add Cue - Wait](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Cue%20-%20Wait.applescript) | Inserir um atraso a tempo. | `CUE_TYPE="wait"` |

## Solução de problemas

- **O cue aparece em outra lista.** Verifique o destino do preset e qualquer lista que você escolheu na janela.
- **Nenhum cue aparece.** Verifique o Edit Mode e o nome do destino. Duplique nomes impede uma correspondência única. Uma lista em falta para a criação se a criação automática da lista estiver desativada.
- **O Fade tem como alvo o Start cue.** Verifique a configuração direta de segmentação e verifique se o Start cue tem um alvo válido.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminho de instalação</strong></summary>

Arquivos de origem · [QLab 4.7+](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Add%20Cue.applescript) · [QLab 5](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Add%20Cue.applescript)

Créditos · Antonio Nunes

Arquivo instalado · `Cue/Add Cue.scpt`

Inicializadores · `initCueConfig()`, `initFadeConfig()`, `initLevelConfig()`

</details>

## Scripts relacionados

- [Set Level](/Qlab-Scripts/pt/docs/Set-Level/) — Ajuste diretamente o ganho de uma cue.
- [Apply Cue Template](/Qlab-Scripts/pt/docs/Apply-Cue-Template/) — Reutilizar as configurações de um modelo.

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
