[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Clean or Reset Cue Name

Limpe caracteres inválidos e restaure o nome padrão do QLab quando uma etiqueta não for utilizável.

## 🚀 Início rápido

**Seleção** — Uma ou mais cues com nomes editáveis.

> [!WARNING]
> Reset pode apagar nomes personalizados. Para remover extensões de arquivos, use Sanitize Q Name.

1. Duplique duas cues Audio.
2. Nome um **Rain/Close** e o outro **?**.
3. Executar **Clean or Reset Cue Name**.

**Resultado esperado**

O slash torna-se um espaço e o rótulo de um caractere cai de volta para o nome padrão.

## Como funciona

O programa avalia cada nome automaticamente. Ele substitui os caracteres proibidos e verifica se há resultados vazios ou inutilizáveis. Salve primeiro as legendas curtas significativas.

## 🧪 Exemplos e configuração

### Manter rótulos curtos significativos

Teste uma abreviatura de dois caracteres ao lado de uma única letra. O programa instalado usa o `MIN_VALID_LENGTH` de 2. Excluir nomes intencionais de uma letra da seleção. O caractere de substituição e o comprimento mínimo são propriedades de implementação, fora do Recall.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Clean or Reset Cue Name](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Clean%20or%20Reset%20Cue%20Name.applescript)

## Solução de problemas

**Um rótulo desapareceu.** Compare- o com o nome padrão. Use **Sanitize Q Name** para extensões de arquivo e sublinhados.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Clean or Reset Cue Name](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Clean%20or%20Reset%20Cue%20Name.applescript) | QLab 4 | `Tools/Clean or Reset Cue Name.scpt` |
| [Clean or Reset Cue Name](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Clean%20or%20Reset%20Cue%20Name.applescript) | QLab 5 | `Tools/Clean or Reset Cue Name.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Add Section Heading](/Qlab-Scripts/pt/docs/Add-Section-Heading/) · [Create Line Check Cues](/Qlab-Scripts/pt/docs/Create-Line-Check-Cues/) · [Move to Cut List](/Qlab-Scripts/pt/docs/Move-to-Cut-List/) · [Renumber select cues](/Qlab-Scripts/pt/docs/Renumber-select-cues/) · [SET COLOR BY TYPE](/Qlab-Scripts/pt/docs/SET-COLOR-BY-TYPE/) · [Sanitize Q Name](/Qlab-Scripts/pt/docs/Sanitize-Q-Name/) · [Show Selection](/Qlab-Scripts/pt/docs/Show-Selection/) · [Speaker Polarity Check](/Qlab-Scripts/pt/docs/Speaker-Polarity-Check/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
