[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Visualização](/Qlab-Scripts/pt/docs/Scripts/#visualização)

# 👁️ Switch List Cue

Ativar uma lista de cues pelo nome ou pela sua posição no workspace.

## 🚀 Início rápido

**Seleção** — Um workspace com várias listas. Não é preciso selecionar cues.

> [!WARNING]
> Reordenar as listas altera os destinos definidos por índice. Prefira os nomes das listas para manter a estrutura do show.

1. Observe os dois primeiros nomes da lista.
2. Execute **Switch List Cue 2**.
3. Confirme a lista selecionada e playhead antes do GO.

**Resultado esperado**

A segunda lista torna-se atual se existir.

## Como funciona

Um nome de lista não vazio tem precedência sobre o índice baseado em apenas um. O Recalls Numerado limpa o nome. A reordenação das listas altera os seus destinos.

## 🧪 Exemplos e configuração

### Manter o destino estável após a reordenação

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Switch List Cue**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set TARGET_LIST_NAME to "Act II"
set PRESERVE_PLAYHEAD to false
```

Utilização **Switch List Cue** com um nome único **Act II** lista. Mova a lista e teste novamente. Para navegação baseada em índice, defina `TARGET_LIST_NAME` para `""` e `USER_CUE_LIST_INDEX` para 2.

## 🔗 Presets de Recall

**Modo de execução** — Conforme a configuração do workspace.

| Recall | Ação | Configurações predefinidas |
| --- | --- | --- |
| [Switch List Cue 1](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Switch%20List%20Cue%201.applescript) | Abra lista 1. | `TARGET_LIST_NAME=""`<br>`USER_CUE_LIST_INDEX=1` |
| [Switch List Cue 2](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Switch%20List%20Cue%202.applescript) | Abra lista 2. | `TARGET_LIST_NAME=""`<br>`USER_CUE_LIST_INDEX=2` |
| [Switch List Cue 3](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Switch%20List%20Cue%203.applescript) | Abra lista 3. | `TARGET_LIST_NAME=""`<br>`USER_CUE_LIST_INDEX=3` |
| [Switch List Cue 4](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Switch%20List%20Cue%204.applescript) | Abra lista 4. | `TARGET_LIST_NAME=""`<br>`USER_CUE_LIST_INDEX=4` |
| [Switch List Cue 5](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Switch%20List%20Cue%205.applescript) | Abra a lista 5. | `TARGET_LIST_NAME=""`<br>`USER_CUE_LIST_INDEX=5` |
| [Switch List Cue 6](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Switch%20List%20Cue%206.applescript) | Abra lista 6. | `TARGET_LIST_NAME=""`<br>`USER_CUE_LIST_INDEX=6` |
| [Switch List Cue 7](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Switch%20List%20Cue%207.applescript) | Abra lista 7. | `TARGET_LIST_NAME=""`<br>`USER_CUE_LIST_INDEX=7` |
| [Switch List Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Switch%20List%20Cue.applescript) | Escolha o destino pelo nome ou índice. | Sem sobreposições explícitas |

## Solução de problemas

**A lista errada abre.** Verifique os nomes duplicados, o índice atribuído e a ordem de lista atual.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Switch List Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/View/Switch%20List%20Cue.applescript) | QLab 4 | `View/Switch List Cue.scpt` |
| [Switch List Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/View/Switch%20List%20Cue.applescript) | QLab 5 | `View/Switch List Cue.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Jump to End](/Qlab-Scripts/pt/docs/Jump-to-End/) · [Navigate Cues](/Qlab-Scripts/pt/docs/Navigate-Cues/) · [Show Mode](/Qlab-Scripts/pt/docs/Show-Mode/) · [Undo Go](/Qlab-Scripts/pt/docs/Undo-Go/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
