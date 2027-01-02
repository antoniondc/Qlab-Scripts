[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Visualização](/Qlab-Scripts/pt/docs/Scripts/#visualização)

# 👁️ Show Mode

Alternar entre Edit Mode e Show Mode com uma revisão opcional pré-voo.

## 🚀 Início rápido

**Seleção** — O workspace em primeiro plano. Não é preciso selecionar cues.

> [!WARNING]
> A troca de modo ignora a regra normal de execução para permitir o retorno ao Edit Mode.

1. Reprodução de ensaio Stop.
2. A partir da execução do Edit Mode **Show Mode**, rever os controlos e confirmar a entrada.
3. Execute novamente para retornar à edição.

**Resultado esperado**

O workspace entra em Show Mode após a confirmação e retorna para Edit Mode sem outro pré-voo.

## Como funciona

O interruptor de modo ignora a política de execução normal para que você possa retornar à edição. Ambas as versões podem relatar as cues quebrado e desarmado. O QLab 5 adiciona informações do patch quando disponíveis.

## 🧪 Exemplos e configuração

### Rever a apresentação antes da entrada

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Show Mode**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set SHOW_MODE_CHECK to true
```

Na janela de pré- voo, prima Escape para cancelar ou Voltar para confirmar. No QLab 5, compare os níveis ao vivo e salvos, mude e roteie com o **Output channel count** Memo. Verifique o som na secretária. Ajustar a bandeira para falso pula o pré- voo.

## 🔗 Recall

[Show Mode](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Show%20Mode.applescript) pode voltar para Edit Mode enquanto o workspace está em Show Mode.

## Solução de problemas

**Os níveis QLab 5 não estão disponíveis.** Verifique ShowControl.py, Python 3 e porta local OSC TCP 53000. Verifique os níveis manualmente. O comando playhead separado usa a porta UDP local 53535.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Show Mode](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/View/Show%20Mode.applescript) | QLab 4.7+ | `View/Show Mode.scpt` |
| [Show Mode](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/View/Show%20Mode.applescript) | QLab 5 | `View/Show Mode.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Jump to End](/Qlab-Scripts/pt/docs/Jump-to-End/) · [Navigate Cues](/Qlab-Scripts/pt/docs/Navigate-Cues/) · [Switch List Cue](/Qlab-Scripts/pt/docs/Switch-List-Cue/) · [Undo Go](/Qlab-Scripts/pt/docs/Undo-Go/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
