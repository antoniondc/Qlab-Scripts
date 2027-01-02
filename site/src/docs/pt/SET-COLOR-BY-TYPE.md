[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Set Color by Type

Aplicar um esquema de cores consistente à cues selecionado por tipo.

## 🚀 Início rápido

**Seleção** — Uma ou mais cues. Teste com um Group, uma cue Audio e uma Memo.

> [!WARNING]
> As cores atuais podem ser substituídas. Para escolher uma cor manualmente, use Set Color.

1. Selecione o teste cues no Edit Mode.
2. Execute **SET COLOR BY TYPE**.
3. Inspecione suas cores na lista de cues.

**Resultado esperado**

O Group é verde, a cue de áudio roxo e o Memo amarelo.

## Como funciona

O mapeamento é definido na implementação. Controle comum cues como Start e Stop usam cinza. Braço, Desarmamento e Wait usam laranja. MIDI e Script cues usam azul.

## 🧪 Exemplos e configuração

### Colorir uma sequência enquanto preserva as exceções

Selecione apenas as cues que deve herdar a paleta. Execute o Recall, então use **Set Color** para aplicar uma exceção manual. Excluir a exceção da próxima vez para preservar sua cor.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [SET COLOR BY TYPE](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/SET%20COLOR%20BY%20TYPE.applescript)

## Solução de problemas

**Uma cor personalizada foi substituída.** Restaure a cor pretendida manualmente. O Recall não mantém um histórico de cores anteriores.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [SET COLOR BY TYPE](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/SET%20COLOR%20BY%20TYPE.applescript) | QLab 4 | `Tools/SET COLOR BY TYPE.scpt` |
| [SET COLOR BY TYPE](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/SET%20COLOR%20BY%20TYPE.applescript) | QLab 5 | `Tools/SET COLOR BY TYPE.scpt` |

Créditos · Desconhecido

</details>

## Scripts relacionados

[Add Section Heading](/Qlab-Scripts/pt/docs/Add-Section-Heading/) · [Clean or Reset Cue Name](/Qlab-Scripts/pt/docs/Clean-or-Reset-Cue-Name/) · [Create Line Check Cues](/Qlab-Scripts/pt/docs/Create-Line-Check-Cues/) · [Move to Cut List](/Qlab-Scripts/pt/docs/Move-to-Cut-List/) · [Renumber select cues](/Qlab-Scripts/pt/docs/Renumber-select-cues/) · [Sanitize Q Name](/Qlab-Scripts/pt/docs/Sanitize-Q-Name/) · [Show Selection](/Qlab-Scripts/pt/docs/Show-Selection/) · [Speaker Polarity Check](/Qlab-Scripts/pt/docs/Speaker-Polarity-Check/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
