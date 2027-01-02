[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Trim Audio Silence

Limites do Trim cue usando a primeira faixa de áudio, sem reproduzir a mídia.

## 🚀 Início rápido

**Seleção** — Cues Audio ou Video com uma faixa de áudio. Instale o FFmpeg no Mac.

1. Duplique uma cue com um chumbo silencioso.
2. Execute **Trim Audio Silence**, revise a contagem de mídia e confirme a análise.
3. Compare os tempos de início e fim.

**Resultado esperado**

Com o exemplo abaixo, o início pode avançar enquanto o fim permanece inalterado. O arquivo permanece intacto.

![Trimming silence from an audio cue](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/trim%20audio.gif)

## Como funciona

O FFmpeg analisa a mídia offline. A análise adaptativa estima um limiar. O modo manual utiliza os limiares configurados e o enchimento. Verifique ataques silenciosos e caudas longas por orelha.

## 🧪 Exemplos e configuração

### Aparar o início e manter a cauda

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Trim Audio Silence**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set AUTO_THRESHOLD to false
set TRIM_START_ENABLED to true
set TRIM_END_ENABLED to false
set START_THRESHOLD_DB to -40
set START_PAD_MS to 100
```

O teste mantém até 100 ms antes do som detectado. Para testar a cauda em uma segunda cópia, habilite `TRIM_END_ENABLED` e configure `END_THRESHOLD_DB` para −45 e `END_PAD_MS` para 2000.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Trim Audio Silence](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Trim%20Audio%20Silence.applescript)

## Solução de problemas

**O início não se moveu.** Verifique se a primeira faixa de áudio tem o silêncio de liderança abaixo do limiar. Verifique a disponibilidade do FFmpeg e o intervalo de corte original.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Trim Audio Silence](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Time%20%26%20Loops/Trim%20Audio%20Silence.applescript) | QLab 4.7+ | `Cue/Inspector/Time & Loops/Trim Audio Silence.scpt` |
| [Trim Audio Silence](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Time%20%26%20Loops/Trim%20Audio%20Silence.applescript) | QLab 5 | `Cue/Inspector/Time & Loops/Trim Audio Silence.scpt` |

Créditos · Mic Pool (adaptado por Antonio Nunes)

</details>

## Scripts relacionados

[QLab Time Loops Multi Toggle](/Qlab-Scripts/pt/docs/QLab-Time-Loops-Multi-Toggle/) · [SPLIT selected Audio Cue at waveform cursor](/Qlab-Scripts/pt/docs/SPLIT-selected-Audio-Cue-at-waveform-cursor/) · [U load nest of cues to waveform CURSOR](/Qlab-Scripts/pt/docs/U-load-nest-of-cues-to-waveform-CURSOR/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
