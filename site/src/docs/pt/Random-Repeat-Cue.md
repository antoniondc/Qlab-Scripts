[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [SFX Variations](/Qlab-Scripts/pt/docs/Scripts/#variações-do-sfx)

# 🎲 Random Repeat Cue

Start e parar um número cue em intervalos aleatórios.

## 🚀 Início rápido

**Seleção** — Uma cue de teste com número exclusivo. A seleção atual é ignorada.

> [!WARNING]
> O Recall fornecido não limita as repetições. Ajuste-o antes de usá-lo em um alvo durante o show.

1. Preparar um teste mudo cue numerado **AMB999**.
2. Configurar o teste finito abaixo antes de acionar o Recall.
3. Tenha uma maneira de parar tanto o script quanto o alvo antes de começar.

**Resultado esperado**

O teste configurado requer dois ciclos de início e paragem. Observe o estado- alvo durante cada atraso.

## Como funciona

Uma contagem loop de zero, por omissão, repete-se indefinidamente. Parar o alvo sozinho poderá deixar o programa de repetição em execução.

## 🧪 Exemplos e configuração

### Limitar um ensaio a dois ciclos

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Random Repeat Cue**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

O Recall original declara apenas o alvo para esta ação. Adicione a declaração `global` extra mostrada aqui para que a implementação possa ler os limites.

```applescript
global LOOP_COUNT, PLAY_DELAY_MIN_MS, PLAY_DELAY_MAX_MS, STOP_DELAY_MIN_MS, STOP_DELAY_MAX_MS
set TARGET_CUE_NUMBER to "AMB999"
set LOOP_COUNT to 2
set PLAY_DELAY_MIN_MS to 500
set PLAY_DELAY_MAX_MS to 1000
set STOP_DELAY_MIN_MS to 1000
set STOP_DELAY_MAX_MS to 1500
```

O primeiro intervalo define a espera antes de iniciar. O segundo define a espera antes de parar. Mantenha cada mínimo ou abaixo do máximo. Confirme que o script termina após dois ciclos antes de usar um resultado ao vivo.

## 🔗 Recall

**Modo de execução** — Conforme a configuração do workspace.

Fonte do Recall · [Random Repeat Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Random%20Repeat%20Cue.applescript)

## Solução de problemas

**A reprodução reinicia inesperadamente.** Pare o programa em execução, bem como o alvo. Verifique se a contagem loop atinge a implementação instalada. Zero repete indefinidamente.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Random Repeat Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/SFX%20Variations/Random%20Repeat%20Cue.applescript) | QLab 4 | `SFX Variations/Random Repeat Cue.scpt` |
| [Random Repeat Cue](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/SFX%20Variations/Random%20Repeat%20Cue.applescript) | QLab 5 | `SFX Variations/Random Repeat Cue.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Loop Cue](/Qlab-Scripts/pt/docs/Loop-Cue/) · [Shuffles child cues inside a Group](/Qlab-Scripts/pt/docs/Shuffles-child-cues-inside-a-Group/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
