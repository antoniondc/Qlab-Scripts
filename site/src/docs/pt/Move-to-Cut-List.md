[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Move to Cut List

Mover cues para fora de uma ordem em execução e restaurá-los mais tarde.

## 🚀 Início rápido

**Seleção** — Uma ou mais cues na lista original ou cues já movidas para a lista de cortes.

> [!WARNING]
> Mantenha os campos `ORIG_` em Notes. Após a restauração, confira a lista original, o número e os triggers.

1. Em uma duplicata workspace selecione uma cue numerado entre dois vizinhos conhecidos.
2. Executar **Move to Cut List**.
3. Encontrar a cue em **Cut List** e inspecionar Notas.

**Resultado esperado**

A cue se move para a lista de cortes com dados de restauração em suas Notas.

![Move to Cut List in use](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Gravacao-231010.gif)

## Como funciona

O script registra a lista original, pai e vizinho cues. Preservar os campos `ORIG_`, incluindo os estados armados e gatilho armazenados.

## 🧪 Exemplos e configuração

### Usar uma lista dedicada para os cortes de ensaio

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Move to Cut List**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set TARGET_LIST_NAME to "Rehearsal cuts"
set COLOR_NAME to "red"
```

Use o mesmo Recall configurado para mover e restaurar um teste cue. Selecione a cue movido para **Rehearsal cuts** e executá-lo novamente. Verifique a lista original, número, grupo e gatilhos. A restauração usa o seguinte irmão, anterior irmão ou índice armazenado.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Move to Cut List](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Move%20to%20Cut%20List.applescript)

Configurações predefinidas

- `TARGET_LIST_NAME` = `"Cut List"`

## Solução de problemas

**Um cue fica na lista de cortes.** Verifique se falta um grupo pai ou um número já usado no destino. Preservar as Notas originais enquanto resolve o conflito.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Move to Cut List](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Move%20to%20Cut%20List.applescript) | QLab 4 | `Tools/Move to Cut List.scpt` |
| [Move to Cut List](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Move%20to%20Cut%20List.applescript) | QLab 5 | `Tools/Move to Cut List.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Add Section Heading](/Qlab-Scripts/pt/docs/Add-Section-Heading/) · [Clean or Reset Cue Name](/Qlab-Scripts/pt/docs/Clean-or-Reset-Cue-Name/) · [Create Line Check Cues](/Qlab-Scripts/pt/docs/Create-Line-Check-Cues/) · [Renumber select cues](/Qlab-Scripts/pt/docs/Renumber-select-cues/) · [SET COLOR BY TYPE](/Qlab-Scripts/pt/docs/SET-COLOR-BY-TYPE/) · [Sanitize Q Name](/Qlab-Scripts/pt/docs/Sanitize-Q-Name/) · [Show Selection](/Qlab-Scripts/pt/docs/Show-Selection/) · [Speaker Polarity Check](/Qlab-Scripts/pt/docs/Speaker-Polarity-Check/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
