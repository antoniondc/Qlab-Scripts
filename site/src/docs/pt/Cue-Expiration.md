[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Cue Expiration

Monitor marcadas cues e teste avanço automático playhead em um workspace de ensaio.

## 🚀 Início rápido

**Seleção** — Um workspace salvo em Edit Mode. Update verifica as Notes e os alvos das cues.

> [!WARNING]
> O Recall de atualização fornecido permite mover o playhead. Ative a opção de diagnóstico antes do primeiro teste.

1. Instale o monitor e o motor correspondentes com Manager.
2. Para QLab 5, habilitar acesso TCP OSC local autorizado na porta 53000.
3. Use as configurações de diagnóstico abaixo antes de executar **Update Cue Expiration**.
4. Verifique **Cue Expiration Status**, então corra **Cue Expiration Stop**.

**Resultado esperado**

Os índices de atualização marcados cues em **EXP.CONFIG**. O modo diagnóstico observa a atividade sem mover o playhead. Verifique o status novamente após Stop.

![Using Cue Expiration in a rehearsal workspace](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Cue%20Expiration.gif)

## Como funciona

Marque uma cue elegível com `EXP:: TRUE` em Notas. Use o `EXP:: FALSE` para desativá-lo e reexecutá-lo. Ambas as versões usam `exp-engine.pl`. QLab 4.7 usa `Cue Expiration Monitor.scpt` e QLab 5 usa `exp-monitor.pl`. Manager instala-os na pasta Ferramentas da versão. Status e Stop chama Cue Expiration Control.

## 🧪 Exemplos e configuração

### Observar uma cue sem avançar

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Update Cue Expiration**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set EXP_MOVE_PLAYHEAD to false
set TARGET_LIST_NAME to "Script Files"
```

Utilização **Update Cue Expiration**. O Recall fornecido permite o movimento, por isso substitua a atribuição verdadeira existente. Compare a conclusão natural com as sequências Stop, Reset, Panic, e reconecte-se numa lista de testes. Ensaie o avanço real separadamente. Uma paragem perto do fim pode assemelhar-se à conclusão.

## 🔗 Presets de Recall

| Recall | Ação | Modo de execução | Configurações predefinidas |
| --- | --- | --- | --- |
| [Update Cue Expiration](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Update%20Cue%20Expiration.applescript) | Reconstruir o índice e iniciar o monitoramento. | Apenas para Edit Mode | `EXP_MOVE_PLAYHEAD=true`<br>`TARGET_LIST_NAME="Script Files"` |
| [Cue Expiration Status](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Cue%20Expiration%20Status.applescript) | Verifique o estado do monitor. | Conforme a configuração do workspace | `EXP_ACTION="status"` |
| [Cue Expiration Stop](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Cue%20Expiration%20Stop.applescript) | Monitorização Stop. | Conforme a configuração do workspace | `EXP_ACTION="stop"` |

## Solução de problemas

**O monitor não liga.** Verifique a autorização OSC e o tempo de execução instalado. Verifique se apenas uma **EXP.CONFIG** O memorando existe. Preservar notas desconhecidas durante a investigação.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Update Cue Expiration](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Cue%20Expiration/Update%20Cue%20Expiration.applescript) | QLab 4.7+ | `Tools/Update Cue Expiration.scpt` |
| [Update Cue Expiration](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Cue%20Expiration/Update%20Cue%20Expiration.applescript) | QLab 5 | `Tools/Update Cue Expiration.scpt` |
| [Cue Expiration Monitor](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Cue%20Expiration/Cue%20Expiration%20Monitor.applescript) | QLab 4.7+ | `Tools/Cue Expiration Monitor.scpt` |
| [Cue Expiration Monitor](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Cue%20Expiration/Cue%20Expiration%20Monitor.applescript) | QLab 5 | `Tools/Cue Expiration Monitor.scpt` |
| [Cue Expiration Control](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Cue%20Expiration/Cue%20Expiration%20Control.applescript) | QLab 4.7+ | `Tools/Cue Expiration Control.scpt` |
| [Cue Expiration Control](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Cue%20Expiration/Cue%20Expiration%20Control.applescript) | QLab 5 | `Tools/Cue Expiration Control.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Startup Scripts](/Qlab-Scripts/pt/docs/Startup-Scripts/) · [Show Mode](/Qlab-Scripts/pt/docs/Show-Mode/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
