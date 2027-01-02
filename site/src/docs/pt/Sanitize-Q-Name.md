[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Sanitize Q Name

Transforme as etiquetas cue derivadas de arquivos em nomes legíveis.

## 🚀 Início rápido

**Seleção** — Cues com nome de exibição. Comece com uma cópia chamada **01_RAIN__LOOP.wav**.

> [!WARNING]
> Não ative a renumeração opcional se outro sistema depender dos números das cues.

1. Aplicar as configurações abaixo e executar **Sanitize Q Name**.
2. Verifique o nome e o número resultantes.

**Resultado esperado**

O exemplo torna-se **Rain Loop** e mantém o seu número cue.

## Como funciona

O programa remove as extensões que seguem reconhecidas e substitui os sublinhados por espaços. A passagem de formatação opcional capitaliza cada palavra. Uma etapa de renumeração separada pode adicionar prefixos e sufixos.

## 🧪 Exemplos e configuração

### Limpar os nomes sem renumeração

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Sanitize Q Name**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set FORBIDDEN_EXTENSIONS to {".wav", ".mp3", ".mp4"}
set REMOVE_DOUBLE_SPACES to true
set REMOVE_LEADING_NUMBERS to true
set NORMALIZE_TO_LOWER to true
set ADD_PREFIX_SUFFIX to false
```

Para preservar a capitalização, como **DJ**, defina `NORMALIZE_TO_LOWER` para `false`. Mantenha `ADD_PREFIX_SUFFIX` desligado para pular o passo de renumeração. Se ativado, `APPLY_TO` escolhe `"q name"` ou `"q number"`.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Sanitize Q Name](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Sanitize%20Q%20Name.applescript)

## Solução de problemas

**Resta uma extensão.** Verifique se o sufixo inclui seu ponto principal e ocorre no final do nome da exibição.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Sanitize Q Name](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Sanitize%20Q%20Name.applescript) | QLab 4 | `Tools/Sanitize Q Name.scpt` |
| [Sanitize Q Name](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Sanitize%20Q%20Name.applescript) | QLab 5 | `Tools/Sanitize Q Name.scpt` |

Créditos · Antonio Nunes / Baseado no trabalho de Sam Schloegel

</details>

## Scripts relacionados

[Add Section Heading](/Qlab-Scripts/pt/docs/Add-Section-Heading/) · [Clean or Reset Cue Name](/Qlab-Scripts/pt/docs/Clean-or-Reset-Cue-Name/) · [Create Line Check Cues](/Qlab-Scripts/pt/docs/Create-Line-Check-Cues/) · [Move to Cut List](/Qlab-Scripts/pt/docs/Move-to-Cut-List/) · [Renumber select cues](/Qlab-Scripts/pt/docs/Renumber-select-cues/) · [SET COLOR BY TYPE](/Qlab-Scripts/pt/docs/SET-COLOR-BY-TYPE/) · [Show Selection](/Qlab-Scripts/pt/docs/Show-Selection/) · [Speaker Polarity Check](/Qlab-Scripts/pt/docs/Speaker-Polarity-Check/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
