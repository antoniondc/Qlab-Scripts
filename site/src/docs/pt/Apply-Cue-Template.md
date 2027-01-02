[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Apply Cue Template

Copie um modelo de roteamento para vários cues enquanto controla quais níveis mudam.

## 🚀 Início rápido

**Seleção** — Cues Audio, Video ou Mic em Edit Mode.

> [!WARNING]
> Silencie as saídas antes de mudar o roteamento. Confira o patch de destino depois de aplicar o template.

1. Em **Script Files**, criar um único **Output channel count** Memo com o número de saídas em Notas.
2. Colocar um modelo compatível **Routing templates**.
3. Selecione um destino cue, execute **Apply Cue Template** e escolha um modelo e modo de roteamento.

**Resultado esperado**

A matriz de destino reflete o modo de roteamento selecionado. Verifique as atribuições master e saída antes da reprodução.

![Applying a template to a selected cue](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Apply%20template.gif)

## Como funciona

Os grupos de modelos podem ser aninhados. Por exemplo, **PA / Stereo** e **Monitors / Stereo** identificar diferentes modelos. Os caminhos completos devem ser únicos. Apenas o nome final determina a convenção ` (Mono)`.

## 🧪 Exemplos e configuração

### Copiar o roteamento enquanto retém o master

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Apply Cue Template**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set TARGET_LIST_NAME to "Script Files"
set TEMPLATE_GROUP_NAME to "Routing templates"
set TEMPLATE_POPUP to false
set ROUTING_MODE to "skip_master"
set AUTO_ADAPT_ROUTING to false
```

Deixe exatamente um modelo elegível no grupo e seus subgrupos. Escolha um destino com entradas correspondentes e um master diferente. Execute a cópia e compare o [audio matrix](/Qlab-Scripts/pt/docs/Recalls/#matriz-de-áudio). O master deve manter o seu valor original. Outros modos incluem `all`, `skip_outputs`, `skip_inputs_master` e `skip_crosspoints`. Reveja `PRESERVE_INPUT_LEVELS` e `COPY_GANGS` antes de uma alteração em lote.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Apply Cue Template](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Apply%20Cue%20Template.applescript)

Configurações predefinidas

- `TARGET_LIST_NAME` = `"Script Files"`
- `TEMPLATE_GROUP_NAME` = `"Routing templates"`

## Solução de problemas

**O programa não pode escolher um modelo.** Verifique a contagem de saída, o nome da lista e os caminhos completos do modelo. Habilite o menu de contexto do modelo quando várias escolhas forem intencionais.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Apply Cue Template](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Audio%20Level/Apply%20Cue%20Template.applescript) | QLab 4 | `Cue/Inspector/Audio Level/Apply Cue Template.scpt` |
| [Apply Cue Template](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Audio%20Level/Apply%20Cue%20Template.applescript) | QLab 5 | `Cue/Inspector/Audio Level/Apply Cue Template.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Set Level](/Qlab-Scripts/pt/docs/Set-Level/) · [Create Line Check Cues](/Qlab-Scripts/pt/docs/Create-Line-Check-Cues/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
