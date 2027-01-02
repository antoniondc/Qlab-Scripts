[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Visualização](/Qlab-Scripts/pt/docs/Scripts/#visualização)

# 👁️ Navigate Cues

Procurar cues por tipo, estado, cor, saída ou alvo compartilhado.

## 🚀 Início rápido

**Seleção** — Selecione uma cue de referência na lista a pesquisar. Para buscar alvos compartilhados, selecione uma cue que aponte para o alvo.

> [!WARNING]
> Para buscar saídas, confira `USER_OUTPUT_COLUMN` e `USER_THRESH`. Alterar a seleção pode afetar um playhead vinculado.

1. Selecione uma referência cue, execute **Navigate Audio Cue** e inspeccionar a cue correspondente.
2. Tenta. **Navigate Broken Cue** para encontrar itens que precisam de atenção.

**Resultado esperado**

A navegação identifica uma correspondência sem reproduzir a cue. Um playhead vinculado pode seguir a seleção.

![Moving between cues with Navigate Cues](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Navigate%20Cue.gif)

## Como funciona

O Recalls dedicado escolhe um filtro. No QLab 5, **Navigate Fade** segue um alvo direto de um controlador ou usa a mídia selecionada cue. O script QLab 4 não tem nenhuma busca Fade dedicada.

## 🧪 Exemplos e configuração

### Encontrar uma cue anterior com o mesmo alvo

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Navigate**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set USER_CUE_MODE to "SHARED"
set NAVCUES_POPUP to false
set USER_DIRECTION to "previous"
```

Utilização **Navigate**. Crie dois Start cues que apontam para o mesmo cue de áudio. Selecione o Start posterior e execute sua cópia. Verifique a correspondência anterior. Para pesquisas de saída, verifique `USER_OUTPUT_COLUMN` e `USER_THRESH`. Para pesquisas de mídia, verifique `USER_INCLUDE_INDIRECT_MEDIA` se os controladores devem ser incluídos. No QLab 5, use **Navigate Fade** Inspecionar duração, modo, nível master e comportamento de parada.

## 🔗 Presets de Recall

| Recall | Ação | Modo de execução | Configurações predefinidas |
| --- | --- | --- | --- |
| [Navigate Audio Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Navigate%20Audio%20Cue.applescript) | Procura as cues de áudio. | Apenas para Edit Mode | `USER_CUE_MODE="AUDIO"` |
| [Navigate Broken Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Navigate%20Broken%20Cue.applescript) | Encontrar as cues com erros. | Apenas para Edit Mode | `USER_CUE_MODE="BROKEN"` |
| [Navigate Color Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Navigate%20Color%20Cue.applescript) | Encontrar cues por cor. | Apenas para Edit Mode | `USER_CUE_MODE="COLOR"` |
| [Navigate Fade](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Navigate%20Fade.applescript) | Inspecione Fades relacionados no QLab 5. | Edit Mode ou Show Mode | `USER_CUE_MODE="FADE"`<br>`NAVCUES_POPUP=true`<br>`USER_PRESELECT_CUE=false` |
| [Navigate Loaded Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Navigate%20Loaded%20Cue.applescript) | Procurar as cues carregado. | Apenas para Edit Mode | `USER_CUE_MODE="LOADED"` |
| [Navigate Output Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Navigate%20Output%20Cue.applescript) | Pesquisa por saída e limiar de nível. | Apenas para Edit Mode | `USER_CUE_MODE="OUTPUT"` |
| [Navigate Paused Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Navigate%20Paused%20Cue.applescript) | Encontrar as cues pausado. | Apenas para Edit Mode | `USER_CUE_MODE="PAUSED"` |
| [Navigate Running Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Navigate%20Running%20Cue.applescript) | Encontra as cues a correr. | Apenas para Edit Mode | `USER_CUE_MODE="RUNNING"` |
| [Navigate Video Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Navigate%20Video%20Cue.applescript) | Procura o vídeo cues. | Apenas para Edit Mode | `USER_CUE_MODE="VIDEO"` |
| [Navigate](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Navigate.applescript) | Usar o modo de pesquisa configurado. | Apenas para Edit Mode | Sem sobreposições explícitas |

## Solução de problemas

**Nenhum resultado aparece.** Verifique a referência e o filtro selecionados. Uma pesquisa para as cues em execução ou carregado necessita de uma cue nesse estado.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Navigate Cues](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/View/Navigate%20Cues.applescript) | QLab 4 | `View/Navigate Cues.scpt` |
| [Navigate Cues](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/View/Navigate%20Cues.applescript) | QLab 5 | `View/Navigate Cues.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Jump to End](/Qlab-Scripts/pt/docs/Jump-to-End/) · [Show Mode](/Qlab-Scripts/pt/docs/Show-Mode/) · [Switch List Cue](/Qlab-Scripts/pt/docs/Switch-List-Cue/) · [Undo Go](/Qlab-Scripts/pt/docs/Undo-Go/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
