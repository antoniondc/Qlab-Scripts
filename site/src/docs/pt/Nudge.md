[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Nudge

Reveja um workspace em linha Nudge cues no QLab 5.

## 🚀 Início rápido

**Seleção** — Somente workspaces que já contenham as Script Cues incorporadas. O repositório atual não inclui o script Nudge nem seu Recall.

> [!WARNING]
> Não foi possível verificar esse procedimento com o código atual. Teste apenas em uma cópia de ensaio.

1. Abra uma cópia de ensaio.
2. Inspecione a Script Cue incorporado e confirme suas configurações de deslocamento, OSC e comportamento de reprodução antes de atirá-lo.
3. Use um teste parado ou pausado cue longe dos limites.

**Resultado esperado**

Para um empurrão para a frente de cinco segundos, verifique se uma cue pausado em dez segundos se move para quinze segundos e permanece pausado.

## Como funciona

Esta é uma descrição do fluxo de trabalho legado. A variante documentada salta as Script Cues, pausa os alvos em execução, solicita uma posição de carga do tempo decorrido menos o pré- espera mais o deslocamento, e então retoma os alvos em execução anteriormente. A fonte incorporada é autoritária.

## 🧪 Exemplos e configuração

### Verifique um deslocamento existente

Verifique a Script Cue local para −10, −5, +5 ou +10 segundos. A variante documentada usa a porta OSC local 53535 sem código de acesso e folhas **Run in separate process** desligado. Verifique sua dependência [Utilities](/Qlab-Scripts/pt/docs/Utilities/). Mantenha sua política de acesso workspace intacta.

## 🔗 Recall

Esta página descreve as cues inline existente. Não existe nenhum Recall.

## Solução de problemas

**A posição não muda.** Verifique o código em linha real e a autorização do OSC. Verifique os estados em pausa e em execução separadamente. Não existe nenhum instalador empacotado para estes cues.

## 🛠️ Arquivos de origem e créditos

Inspecione a aba Script no workspace original. Nenhum arquivo de origem autônomo está incluído neste repositório.

## Scripts relacionados

[Jump to End](/Qlab-Scripts/pt/docs/Jump-to-End/) · [Playhead controls](/Qlab-Scripts/pt/docs/Playhead/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
