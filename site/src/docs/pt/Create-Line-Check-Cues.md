[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Create Line Check Cues

Compila uma sequência de verificação de linha a partir dos nomes de saída configurados.

## 🚀 Início rápido

**Seleção** — Um workspace de teste salvo. Para o modo de áudio, selecione uma cue Audio ou Video ou uma cue que aponte diretamente para ela. O modo Speech usa arquivos gerados.

> [!WARNING]
> Antes de liberar as saídas, confira o nível do sinal de teste e a ação de parada. Confirme se o patch corresponde às conexões do local.

1. Mude as saídas.
2. Verifique os nomes de saída abaixo.
3. Execute **Create Line Check Cues** e escolha as opções de avanço e desvanecer quando solicitado.
4. Inspecione o grupo antes de desmutar.

**Resultado esperado**

O grupo contém uma sequência para os canais configurados. Verifique a primeira e última rotas contra o patch.

![Creating a set of line check cues](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Check%20line.gif)

## Como funciona

Digite nomes separados por vírgulas, como `Left,Right` nas Notas de **Output channel names** em **Script Files**. Ambas as implementações inicializam a saída e sub-níveis para 0. O código que lê Memos de nível é comentado. Modo Audio constrói controles e desvanece. Modo de fala gera anúncios de canal.

## 🧪 Exemplos e configuração

### Ajustar o ritmo de uma verificação

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Create Line Check Cues**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set SOUNDCHECK_MODE to "audio"
set TARGET_LIST_NAME to ""
set LINE_CHECK_POPUP to true
set FADE_DURATION to 1
set FOLLOW_WAIT to 2
```

Escolha o avanço automático para um teste com duas saídas. Inspecione os fades de um segundo e a configuração de dois segundos. Verifique a ação de parada e o roteamento real na mesa antes da reprodução.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Create Line Check Cues](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Create%20Line%20Check%20Cues.applescript)

Configurações predefinidas

- `FADE_DURATION` = `1`
- `FOLLOW_WAIT` = `2`

## Solução de problemas

**Não aparece nenhuma sequência.** Verifique os nomes dos canais Memo, lista de destino e mídia de origem selecionada.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Create Line Check Cues](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Create%20Line%20Check%20Cues.applescript) | QLab 4 | `Tools/Create Line Check Cues.scpt` |
| [Create Line Check Cues](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Create%20Line%20Check%20Cues.applescript) | QLab 5 | `Tools/Create Line Check Cues.scpt` |

Créditos · Antonio Nunes / Baseado em Ben Smith & Rich Walsh

</details>

## Scripts relacionados

[Add Section Heading](/Qlab-Scripts/pt/docs/Add-Section-Heading/) · [Clean or Reset Cue Name](/Qlab-Scripts/pt/docs/Clean-or-Reset-Cue-Name/) · [Move to Cut List](/Qlab-Scripts/pt/docs/Move-to-Cut-List/) · [Renumber select cues](/Qlab-Scripts/pt/docs/Renumber-select-cues/) · [SET COLOR BY TYPE](/Qlab-Scripts/pt/docs/SET-COLOR-BY-TYPE/) · [Sanitize Q Name](/Qlab-Scripts/pt/docs/Sanitize-Q-Name/) · [Show Selection](/Qlab-Scripts/pt/docs/Show-Selection/) · [Speaker Polarity Check](/Qlab-Scripts/pt/docs/Speaker-Polarity-Check/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
