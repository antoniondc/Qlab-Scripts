[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Set Color

Escolha uma cor para vários cues ou a lista de cues atual.

## 🚀 Início rápido

**Seleção** — Selecione as cues que deseja colorir. Sem seleção, a operação abrange a lista atual.

> [!WARNING]
> Use `EXTENDED_COLORS` para ampliar a paleta. Confira as cores disponíveis em cada versão do QLab.

1. Selecione dois ensaios cues.
2. Execute **Set color**, escolha uma cor e compare seus rótulos.

**Resultado esperado**

As cues selecionadas partilham a cor escolhida. Os outros cues mantêm as suas etiquetas.

![Set Color in use](/Qlab-Scripts/wiki/Imagens/Captura%20de%20Tela%202026-12-31%20%C3%A0s%2000.02.49.png)

## Como funciona

O selecionador usa a paleta suportada pela versão atual. O recuo da seleção em branco pode afetar a própria lista.

## 🧪 Exemplos e configuração

### Usar a paleta padrão

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Set color**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set EXTENDED_COLORS to false
```

Execute a cópia e escolha uma cor básica. Para testar a paleta expandida, defina `EXTENDED_COLORS` para `true` e compare as opções no Mac de reprodução.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Set color](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Set%20color.applescript)

## Solução de problemas

**A lista mudou de cor.** Assinale se as cues estão selecionados quando os Recall correrem. Restaure a cor da lista com uma seleção vazia.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Set Color](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Basics/Set%20Color.applescript) | QLab 4 | `Cue/Inspector/Basics/Set Color.scpt` |
| [Set Color](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Basics/Set%20Color.applescript) | QLab 5 | `Cue/Inspector/Basics/Set Color.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[QLab Multi Toggle](/Qlab-Scripts/pt/docs/QLab-Multi-Toggle/) · [Re-Target Files](/Qlab-Scripts/pt/docs/Re-Target-Files/) · [Reveal target audio file in finder](/Qlab-Scripts/pt/docs/Reveal-target-audio-file-in-finder/) · [Skip Disarmed Cues](/Qlab-Scripts/pt/docs/Skip-Disarmed-Cues/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
