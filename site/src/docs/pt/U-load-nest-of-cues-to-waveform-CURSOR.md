[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Load a nested sequence at the waveform cursor

Load uma sequência aninhada na posição de onda de uma criança cue no QLab 4.

## 🚀 Início rápido

**Seleção** — Selecione uma cue filha com duração definida dentro de um Group em modo de sequência em uma cue list. Cue Carts não são aceitos.

> [!WARNING]
> O cálculo pressupõe que as cues anteriores levam à cue filha selecionada. Confira manualmente os tempos de espera e os modos de continuação.

1. Coloque o cursor a meio caminho através de uma criança cue de áudio.
2. Execute o script da biblioteca QLab 4.
3. Inspecione a posição carregada antes da reprodução.

**Resultado esperado**

A sequência pai carrega no deslocamento calculado para a criança selecionada.

## Como funciona

O programa pára a criança selecionada e carrega a sequência de inclusão. Ele calcula o deslocamento da fração pré- espera e transcorrida da criança. Para um Group que inicia o seu primeiro filho e vai para o próximo cue, o que precede o auto-segue, adiciona as durações e continua automaticamente a adicionar pós- espera.

## 🧪 Exemplos e configuração

### Conta de uma cue anterior

Use um primeiro cue de cinco segundos com auto-seguir, um segundo cue de dez segundos e espera zero. Coloque o cursor a meio do segundo cue. Verifique se há um deslocamento pai de cerca de dez segundos.

## 🔗 Recall

Execute a implementação do QLab 4 diretamente. O pacote não inclui um Recall para este script.

## Solução de problemas

**A compensação é inesperada.** Verifique o modo pai, espera, continua as configurações e o último filho selecionado. Uma quebra manual pode invalidar a sequência assumida.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [U- load nest of cues to waveform CURSOR](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Time%20%26%20Loops/U-%20load%20nest%20of%20cues%20to%20waveform%20CURSOR.applescript) | QLab 4 | `Cue/Inspector/Time & Loops/U- load nest of cues to waveform CURSOR.scpt` |

Créditos · Desconhecido

</details>

## Scripts relacionados

[QLab Time Loops Multi Toggle](/Qlab-Scripts/pt/docs/QLab-Time-Loops-Multi-Toggle/) · [SPLIT selected Audio Cue at waveform cursor](/Qlab-Scripts/pt/docs/SPLIT-selected-Audio-Cue-at-waveform-cursor/) · [Trim Audio Silence](/Qlab-Scripts/pt/docs/Trim-Audio-Silence/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
