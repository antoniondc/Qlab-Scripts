[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [SFX Variations](/Qlab-Scripts/pt/docs/Scripts/#variações-do-sfx)

# 🎲 Shuffle cues inside a Group

Reordene as cues filhas de um Group numerado e ajuste suas transições.

## 🚀 Início rápido

**Seleção** — Um Group identificado pelo número da cue. Use uma cópia com pelo menos três cues filhas.

> [!WARNING]
> A ordem das cues será alterada. Verifique as transições antes de habilitar a reprodução automática.

1. Número do teste Group **FOLD001**.
2. Aplicar as configurações abaixo e executar **Shuffles child cues inside a Group**.
3. Inspecione a nova ordem antes da reprodução.

**Resultado esperado**

O programa tenta uma ordem diferente sem iniciar o Group. Verifique o modo de continuação da última criança.

## Como funciona

O programa pode alterar os modos pós- espera e continuar, assim como a ordem. Pode tentar novamente se o shuffle repetir a ordem anterior.

## 🧪 Exemplos e configuração

### Embaralhar sem iniciar a sequência

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Shuffles child cues inside a Group**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set GROUP_CUE_NUMBER to "FOLD001"
set SHUFFLE_ENABLED to true
set AUTO_START_GROUP to false
set AVOID_SAME_ORDER to true
```

Rotular as cues filhas A, B e C. Compare a ordem antes e depois. Reveja `OVERLAP_SECONDS` e o tempo resultante antes de habilitar a reprodução automática.

## 🔗 Recall

**Modo de execução** — Conforme a configuração do workspace.

Fonte do Recall · [Shuffles child cues inside a Group](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Shuffles%20child%20cues%20inside%20a%20Group.applescript)

## Solução de problemas

**A ordem parece inalterada.** Verifique o número Group e o interruptor shuffle. Um pequeno conjunto de cues filhas tem poucas ordens possíveis.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Shuffles child cues inside a Group](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/SFX%20Variations/Shuffles%20child%20cues%20inside%20a%20Group.applescript) | QLab 4 | `SFX Variations/Shuffles child cues inside a Group.scpt` |
| [Shuffles child cues inside a Group](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/SFX%20Variations/Shuffles%20child%20cues%20inside%20a%20Group.applescript) | QLab 5 | `SFX Variations/Shuffles child cues inside a Group.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Loop Cue](/Qlab-Scripts/pt/docs/Loop-Cue/) · [Random Repeat Cue](/Qlab-Scripts/pt/docs/Random-Repeat-Cue/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
