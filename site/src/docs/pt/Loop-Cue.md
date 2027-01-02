[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [SFX Variations](/Qlab-Scripts/pt/docs/Scripts/#variações-do-sfx)

# 🎲 Loop Cue

Defina uma cue numerado para repetir um número fixo de vezes ou loop indefinidamente.

## 🚀 Início rápido

**Seleção** — Uma cue numerada que permita loop. O número da cue identifica o alvo.

> [!WARNING]
> Uma cue em loop pode continuar tocando. Prepare uma cue Stop.

1. Preparar uma cue de áudio numerado **AMB006**.
2. Aplicar as configurações finitas abaixo e executar **Loop Cue**.
3. Inspecione o Tempo e os Loops antes da reprodução.

**Resultado esperado**

O alvo tem uma contagem de jogo de três com loop infinito desligado. Ele não começa automaticamente.

## Como funciona

O número de destino tem precedência sobre a seleção. Um loop infinito forçado ou uma contagem de reprodução não positiva permite a reprodução contínua. Mantenha um Stop cue pronto.

## 🧪 Exemplos e configuração

### Preparar três repetições sem iniciar a reprodução

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Loop Cue**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set TARGET_CUE_NUMBER to "AMB006"
set AUTO_START to false
set FORCE_INFINITE_LOOP to false
set PLAY_COUNT to 3
```

Verifique a contagem primeiro. Para uma única jogada, mude a contagem para 1. Habilite o `AUTO_START` apenas quando o alvo estiver seguro para iniciar.

## 🔗 Recall

**Modo de execução** — Conforme a configuração do workspace.

Fonte do Recall · [Loop Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Loop%20Cue.applescript)

## Solução de problemas

**O cue continua a fazer loop.** Verifique tanto a bandeira de força como a contagem. Stop uma cue já em execução antes de voltar a testar.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Loop Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/SFX%20Variations/Loop%20Cue.applescript) | QLab 4 | `SFX Variations/Loop Cue.scpt` |
| [Loop Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/SFX%20Variations/Loop%20Cue.applescript) | QLab 5 | `SFX Variations/Loop Cue.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Random Repeat Cue](/Qlab-Scripts/pt/docs/Random-Repeat-Cue/) · [Shuffles child cues inside a Group](/Qlab-Scripts/pt/docs/Shuffles-child-cues-inside-a-Group/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
