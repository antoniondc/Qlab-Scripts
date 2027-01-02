[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Visualização](/Qlab-Scripts/pt/docs/Scripts/#visualização)

# 👁️ Undo Go

Pare a sequência GO anterior e cancelar esperas pendentes, sempre que possível.

## 🚀 Início rápido

**Seleção** — A sequência de reprodução atual. Use uma lista de ensaio isolada.

> [!WARNING]
> As ações Stop e Panic podem interromper cues em execução. Não é possível desfazer comandos já enviados a sistemas externos.

1. Crie uma cue de áudio curto com um pré-espera de cinco segundos.
2. Pressione GO e acionar **Undo Go** durante a espera.
3. Observe as cues ativo e a posição da lista.

**Resultado esperado**

O início pendente deverá ser cancelado. Verifique a sequência armada anterior antes de carregar novamente no GO.

![Using Undo Go after a playback action](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Undo%20Go.gif)

## Como funciona

O script procura para trás por uma sequência armada e avalia esperas, execução de alvos e desvanece. Ele pode parar ou pânico afetado cues. Os comandos externos já enviados não podem ser lembrados.

## 🧪 Exemplos e configuração

### Testar uma sequência ligada

Use dois ensaios inofensivos cues com auto-continuar e uma segunda ação atrasada. Ative o GO uma vez e desfaça durante o atraso. Verifique tanto as cues ativo quanto a posição de reprodução. Mantenha os gatilhos externos desligados.

## 🔗 Recall

**Modo de execução** — Conforme a configuração do workspace.

Fonte do Recall · [Undo Go](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Undo%20Go.applescript)

## Solução de problemas

**A posição original permanece.** Verifique se existe uma sequência armada anterior. Inspecione os alvos ativos e aguarde antes de tentar outro GO.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Undo Go](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/View/Undo%20Go.applescript) | QLab 4 | `View/Undo Go.scpt` |
| [Undo Go](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/View/Undo%20Go.applescript) | QLab 5 | `View/Undo Go.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Jump to End](/Qlab-Scripts/pt/docs/Jump-to-End/) · [Navigate Cues](/Qlab-Scripts/pt/docs/Navigate-Cues/) · [Show Mode](/Qlab-Scripts/pt/docs/Show-Mode/) · [Switch List Cue](/Qlab-Scripts/pt/docs/Switch-List-Cue/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
