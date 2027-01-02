[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Controle](/Qlab-Scripts/pt/docs/Scripts/#controle)

# 🎛️ Playhead controls

Mova o QLab 5 playhead sem enviar o GO.

## 🚀 Início rápido

**Seleção** — A cue list ativa. **Selected Cue** exige exatamente uma cue selecionada.

1. Abra uma lista de ensaios com três entradas.
2. Selecione a cue do meio e acionar **Playhead - Selected Cue**.
3. Verifique o playhead antes de usar o GO.

**Resultado esperado**

O playhead move-se para a cue médio sem o iniciar.

## Como funciona

Next e Previous movem o playhead no workspace capturado. Selected Cue usa a seleção e deixa a posição inalterada quando a contagem de seleção não é uma.

## 🧪 Exemplos e configuração

### Mover uma cue em qualquer direcção

A partir da execução cue do meio **Playhead - Next** e verificar o terceiro cue. Executar **Playhead - Previous** para voltar ao meio. Escolha um Recall para a direcção. Não é necessário nenhum parâmetro de deslocamento.

## 🔗 Presets de Recall

**Modo de execução** — Edit Mode ou Show Mode.

| Recall | Ação |
| --- | --- |
| [Playhead - Next](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Playhead%20-%20Next.applescript) | Desce uma cue. |
| [Playhead - Previous](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Playhead%20-%20Previous.applescript) | Subam uma cue. |
| [Playhead - Selected Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Playhead%20-%20Selected%20Cue.applescript) | Mover para a cue selecionada. |

## Solução de problemas

**A posição não mudou.** Verifique os limites da frente workspace e lista. Para Selected Cue, limpar seleções extras.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Próximo passo](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Control/Playhead/Next.applescript) | QLab 5 | `Control/Playhead/Next.scpt` |
| [Previous](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Control/Playhead/Previous.applescript) | QLab 5 | `Control/Playhead/Previous.scpt` |
| [Selected Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Control/Playhead/Selected%20Cue.applescript) | QLab 5 | `Control/Playhead/Selected Cue.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Navigate Cues](/Qlab-Scripts/pt/docs/Navigate-Cues/) · [Jump to End](/Qlab-Scripts/pt/docs/Jump-to-End/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
