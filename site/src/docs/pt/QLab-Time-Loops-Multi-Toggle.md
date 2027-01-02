[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 QLab Time & Loops Multi Toggle

Altere as configurações de loop, taxa ou pitch em vários cues.

## 🚀 Início rápido

**Seleção** — Selecione cues que tenham a propriedade desejada, como duas cues Audio curtas.

> [!WARNING]
> Verifique separadamente os loops infinitos, a velocidade e a preservação do pitch. Prepare uma ação de parada.

1. Use a configuração de duas reproduções abaixo.
2. Execute **QLab Time & Loops Multi Toggle**.
3. Inspecione ambos as cues em Tempo e Loops.

**Resultado esperado**

Ambos as cues têm o loop infinito desativado e uma contagem de jogo de dois.

## Como funciona

O modo absoluto escreve o valor solicitado. O modo relativo alterna o loop infinito para a ação loop. Para classificar, multiplica a taxa atual em 1, 25 e roda em duas casas decimais.

## 🧪 Exemplos e configuração

### Definir uma contagem de reprodução finitas

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **QLab Time & Loops Multi Toggle**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set CUE_PROPERTY to "loop"
set RELATIVE_MODE to false
set LOOP_INFINITE to false
set PLAY_COUNT to 2
```

Para um teste de taxa, mude `CUE_PROPERTY` para `"rate"`, mantenha o modo relativo desligado e defina `RATE_VALUE` para `1.0`. Verifique a preservação de pitch separadamente antes da audição.

## 🔗 Recall

**Modo de execução** — Conforme a configuração do workspace.

Fonte do Recall · [QLab Time & Loops Multi Toggle](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/QLab%20Time%20%26%20Loops%20Multi%20Toggle.applescript)

## Solução de problemas

**O estado loop muda cada vez.** Verifique se o `RELATIVE_MODE` é explicitamente falso. Mantenha uma ação de parada pronta para testes loop.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [QLab Time & Loops Multi Toggle](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Time%20%26%20Loops/QLab%20Time%20%26%20Loops%20Multi%20Toggle.applescript) | QLab 4 | `Cue/Inspector/Time & Loops/QLab Time & Loops Multi Toggle.scpt` |
| [QLab Time & Loops Multi Toggle](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Time%20%26%20Loops/QLab%20Time%20%26%20Loops%20Multi%20Toggle.applescript) | QLab 5 | `Cue/Inspector/Time & Loops/QLab Time & Loops Multi Toggle.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[SPLIT selected Audio Cue at waveform cursor](/Qlab-Scripts/pt/docs/SPLIT-selected-Audio-Cue-at-waveform-cursor/) · [Trim Audio Silence](/Qlab-Scripts/pt/docs/Trim-Audio-Silence/) · [U load nest of cues to waveform CURSOR](/Qlab-Scripts/pt/docs/U-load-nest-of-cues-to-waveform-CURSOR/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
