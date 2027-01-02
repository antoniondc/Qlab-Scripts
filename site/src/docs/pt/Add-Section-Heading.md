[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Add Section Heading

Molde uma seção da lista de cues com Memo cues.

## 🚀 Início rápido

**Seleção** — Um intervalo contínuo de cues na mesma cue list.

> [!WARNING]
> Confira os modos de continuação nas duas extremidades da seleção antes de pressionar GO.

1. Selecione três cues adjacentes.
2. Execute **Add Section Heading** com as configurações abaixo.
3. Digite **Act II** quando solicitado.

**Resultado esperado**

Uma Memo é inserida em cada extremidade da seleção. O QLab 4 acrescenta **(START)** e **(END)** para **Act II**. O QLab 5 usa **Act II** para ambos.

![Add Section Heading in use](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Gravacao-182657.gif)

## Como funciona

O programa grava o primeiro e últimas cues selecionado antes de inserir qualquer um dos cabeçalhos. Verifique o modo de continuação em cada limite.

## 🧪 Exemplos e configuração

### Marcar os dois extremos de uma cena

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Add Section Heading**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set HEADING_POSITION to "section"
set SECTION_NAME to "Act II"
set MEMO_AUTO_CONTINUE to false
```

Utilização **before** ou **after** em substituição de **section** para um único Memo. Confirme que as cues original mantém a sua ordem. Defina `MEMO_AUTO_CONTINUE` para `true` apenas se os cabeçalhos devem avançar automaticamente.

## 🔗 Recall

**Modo de execução** — Conforme a configuração do workspace.

Fonte do Recall · [Add Section Heading](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Add%20Section%20Heading.applescript)

## Solução de problemas

**Só aparece um Memo.** Verifique a configuração da posição e remova quaisquer marcas de comentários principais da atribuição.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Add Section Heading](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Add%20Section%20Heading.applescript) | QLab 4 | `Tools/Add Section Heading.scpt` |
| [Add Section Heading](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Add%20Section%20Heading.applescript) | QLab 5 | `Tools/Add Section Heading.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Clean or Reset Cue Name](/Qlab-Scripts/pt/docs/Clean-or-Reset-Cue-Name/) · [Create Line Check Cues](/Qlab-Scripts/pt/docs/Create-Line-Check-Cues/) · [Move to Cut List](/Qlab-Scripts/pt/docs/Move-to-Cut-List/) · [Renumber select cues](/Qlab-Scripts/pt/docs/Renumber-select-cues/) · [SET COLOR BY TYPE](/Qlab-Scripts/pt/docs/SET-COLOR-BY-TYPE/) · [Sanitize Q Name](/Qlab-Scripts/pt/docs/Sanitize-Q-Name/) · [Show Selection](/Qlab-Scripts/pt/docs/Show-Selection/) · [Speaker Polarity Check](/Qlab-Scripts/pt/docs/Speaker-Polarity-Check/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
