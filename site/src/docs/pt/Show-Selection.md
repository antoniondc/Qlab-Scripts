[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Show Selection

Selecione uma lista de apresentação ou atribua membros do elenco aos controles de caracteres.

## 🚀 Início rápido

**Seleção** — Um workspace configurado. O modo List exige cue lists compatíveis. O modo Cast usa os grupos de personagens e elenco do show.

> [!WARNING]
> Confira um personagem representativo antes de continuar. Ao editar o template, preserve os dados de estado em Notes.

1. Use a cópia do modo lista abaixo em Edit Mode.
2. Execute **Show Selection** e escolher uma lista de ensaios.
3. Confirme a lista atual antes do GO.

**Resultado esperado**

A lista escolhida torna-se atual. O elenco preset fornecido permanece disponível separadamente.

![Choosing cues in Show Selection](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Show%20Selection.gif)

## Como funciona

O modo A funciona com cue lists. O modo B atualiza os alvos de controlo do elenco. O Recall fornecido usa B e AUTO. Manter **Script Files**, **Show Select**, **Character**, **Cast** e **Current Cast** Consistente com o modelo.

## 🧪 Exemplos e configuração

### Escolha uma lista manualmente

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Show Selection**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set SHOW_SEL_MODE to "A"
set RUN_MODE_DEFAULT to "MANUAL"
set SHOW_CUE_INPUT_MODE to "PROMPT"
```

Para as mudanças de elenco mude para `"B"` e tente um caractere. Verifique o alvo de controle e status Memo. Use `"LIST"` para ShowCuePicker ou `"MANUAL"` para a entrada cue- number onde for oferecido. Use `SHOW_EXCLUDED_LISTS` para ocultar listas de utilitários.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Show Selection](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Show%20Selection.applescript)

Configurações predefinidas

- `SHOW_SEL_MODE` = `"B"`
- `RUN_MODE_DEFAULT` = `"AUTO"`

## Solução de problemas

**Falta um espectáculo ou um actor.** Verifique as listas excluídas, os itens de elenco e a correspondência de agendamento. Preservar as Notas de status e o grupo `CAST.Current` reservado.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Show Selection](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Show%20Selection.applescript) | QLab 4 | `Tools/Show Selection.scpt` |
| [Show Selection](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Show%20Selection.applescript) | QLab 5 | `Tools/Show Selection.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Add Section Heading](/Qlab-Scripts/pt/docs/Add-Section-Heading/) · [Clean or Reset Cue Name](/Qlab-Scripts/pt/docs/Clean-or-Reset-Cue-Name/) · [Create Line Check Cues](/Qlab-Scripts/pt/docs/Create-Line-Check-Cues/) · [Move to Cut List](/Qlab-Scripts/pt/docs/Move-to-Cut-List/) · [Renumber select cues](/Qlab-Scripts/pt/docs/Renumber-select-cues/) · [SET COLOR BY TYPE](/Qlab-Scripts/pt/docs/SET-COLOR-BY-TYPE/) · [Sanitize Q Name](/Qlab-Scripts/pt/docs/Sanitize-Q-Name/) · [Speaker Polarity Check](/Qlab-Scripts/pt/docs/Speaker-Polarity-Check/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
