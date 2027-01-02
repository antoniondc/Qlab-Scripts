[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Renumber select cues

Construa uma sequência numerada em toda a seleção.

## 🚀 Início rápido

**Seleção** — Cues na ordem desejada. Comece com cópias fora de grupos.

> [!WARNING]
> Atualize os comandos OSC externos e os scripts que usam números fixos de cues.

1. Selecione três teste cues.
2. Executar **Renumber Select Cues**.
3. Escolha um valor inicial de 10 e um incremento de 10 com as configurações abaixo.

**Resultado esperado**

Os números cue lêem 10, 20 e 30 quando nenhum prefixo ou sufixo é aplicado.

![Renumber select cues in use](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Gravacao-000020.gif)

## Como funciona

O programa pode escrever números cue ou nomes cue. Os sufixos Group mudam a forma como as cues filhas são numeradas. Verifique os controlos externos que se referem a números literais.

## 🧪 Exemplos e configuração

### Deixar espaço entre cues

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Renumber Select Cues**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set APPLY_TO to "q number"
set DEFAULT_INCREMENT to 10
set INCREMENT_POPUP to true
set PREFIX_POPUP to false
set SUFFIX_POPUP to false
set USE_GROUP_SUFFIX to false
```

Insira um quarto cue entre 10 e 20 e numere-o 15. Se apenas os rótulos mudarem, defina `APPLY_TO` para `"q name"` em uma cópia separada.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Renumber Select Cues](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Renumber%20Select%20Cues.applescript)

## Solução de problemas

**Os nomes mudaram em vez de números.** Verifique a propriedade de destino e restaure as etiquetas originais da cópia de ensaio.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Renumber select cues](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Renumber%20select%20cues.applescript) | QLab 4 | `Tools/Renumber select cues.scpt` |
| [Renumber select cues](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Renumber%20select%20cues.applescript) | QLab 5 | `Tools/Renumber select cues.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Add Section Heading](/Qlab-Scripts/pt/docs/Add-Section-Heading/) · [Clean or Reset Cue Name](/Qlab-Scripts/pt/docs/Clean-or-Reset-Cue-Name/) · [Create Line Check Cues](/Qlab-Scripts/pt/docs/Create-Line-Check-Cues/) · [Move to Cut List](/Qlab-Scripts/pt/docs/Move-to-Cut-List/) · [SET COLOR BY TYPE](/Qlab-Scripts/pt/docs/SET-COLOR-BY-TYPE/) · [Sanitize Q Name](/Qlab-Scripts/pt/docs/Sanitize-Q-Name/) · [Show Selection](/Qlab-Scripts/pt/docs/Show-Selection/) · [Speaker Polarity Check](/Qlab-Scripts/pt/docs/Speaker-Polarity-Check/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
