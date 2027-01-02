[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Split an cue de áudio at the waveform cursor

Dividir uma cue de áudio em dois segmentos no cursor de forma de onda.

## 🚀 Início rápido

**Seleção** — Exatamente uma cue Audio. Mantenha o QLab em primeiro plano e habilite a permissão de Acessibilidade.

> [!WARNING]
> Após dividir a cue, confira a sincronização, os fades e os alvos das cues seguintes. Faça o primeiro teste em uma cópia.

1. Duplique uma cue de dez segundos com uma taxa de 1 e o tempo de início de zero.
2. Coloque o cursor de forma de onda em quatro segundos.
3. Executar **SPLIT selected Audio Cue at waveform cursor**.

**Resultado esperado**

O original termina em quatro segundos e a cópia começa ali. Os limites externos ainda se estendem em dez segundos.

## Como funciona

O programa calcula o limite a partir da fração transcorrida da cue e usa Copiar e Colar para criar o segundo segmento. A área de transferência pode mudar.

## 🧪 Exemplos e configuração

### Dividir uma região aparada

Use uma cue aparado de dois a oito segundos. Clique na metade da região ativa e execute o Recall. Verifique a junção em cinco segundos e verifique o fade, os modos de continuação e os alvos a jusante.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [SPLIT selected Audio Cue at waveform cursor](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/SPLIT%20selected%20Audio%20Cue%20at%20waveform%20cursor.applescript)

## Solução de problemas

**A divisão é rejeitada.** Mantenha o cursor a mais de um milissegundo de cada borda. Verifique a Acessibilidade, foco de primeiro plano e contagem de seleção.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [SPLIT selected Audio Cue at waveform cursor](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Time%20%26%20Loops/SPLIT%20selected%20Audio%20Cue%20at%20waveform%20cursor.applescript) | QLab 4 | `Cue/Inspector/Time & Loops/SPLIT selected Audio Cue at waveform cursor.scpt` |
| [SPLIT selected Audio Cue at waveform cursor](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Time%20%26%20Loops/SPLIT%20selected%20Audio%20Cue%20at%20waveform%20cursor.applescript) | QLab 5 | `Cue/Inspector/Time & Loops/SPLIT selected Audio Cue at waveform cursor.scpt` |

Créditos · Desconhecido

</details>

## Scripts relacionados

[QLab Time Loops Multi Toggle](/Qlab-Scripts/pt/docs/QLab-Time-Loops-Multi-Toggle/) · [Trim Audio Silence](/Qlab-Scripts/pt/docs/Trim-Audio-Silence/) · [U load nest of cues to waveform CURSOR](/Qlab-Scripts/pt/docs/U-load-nest-of-cues-to-waveform-CURSOR/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
