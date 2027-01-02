[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Speaker Polarity Check

Comparar amostras de ensaio normais e invertidas num QLab 4 workspace.

## 🚀 Início rápido

**Seleção** — As cues de teste numeradas e o controle **SPC** do template de polaridade. Não é preciso selecionar cues.

> [!WARNING]
> O teste pode emitir áudio. Pare a amostra antes de mudar a saída.

1. Mude as saídas e verifique o roteamento.
2. Executar **Speaker Polarity Check**, escolher **80 Hz** e declinar a inversão.
3. Utilização **STOP** antes de mudar de rumo.

**Resultado esperado**

O endereço de seleção normal cue **n80**. Confirme a saída pretendida antes de ouvir em um nível controlado.

## Como funciona

A amostra determina o sufixo do número cue. A polaridade normal usa o prefixo **n** e polaridade invertida usa **i**. Os endereços da opção de parada **SPC**.

## 🧪 Exemplos e configuração

### Compare a mesma amostra duas vezes

Verifica isso. **n80** e **i80** existe e partilha a rota pretendida. Repita o teste de 80 Hz com a inversão ativada. Verifique **i80**, então pare o teste.

## 🔗 Recall

Execute a implementação do QLab 4 diretamente. O pacote não inclui um Recall para este script.

## Solução de problemas

**A amostra errada começa.** Verifique os números cue, o **SPC** grupo e a frequência selecionada. Pare o teste antes de mudar o roteamento.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Speaker Polarity Check](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Speaker%20Polarity%20Check.applescript) | QLab 4 | `Tools/Speaker Polarity Check.scpt` |

Créditos · Ben Smith

</details>

## Scripts relacionados

[Add Section Heading](/Qlab-Scripts/pt/docs/Add-Section-Heading/) · [Clean or Reset Cue Name](/Qlab-Scripts/pt/docs/Clean-or-Reset-Cue-Name/) · [Create Line Check Cues](/Qlab-Scripts/pt/docs/Create-Line-Check-Cues/) · [Move to Cut List](/Qlab-Scripts/pt/docs/Move-to-Cut-List/) · [Renumber select cues](/Qlab-Scripts/pt/docs/Renumber-select-cues/) · [SET COLOR BY TYPE](/Qlab-Scripts/pt/docs/SET-COLOR-BY-TYPE/) · [Sanitize Q Name](/Qlab-Scripts/pt/docs/Sanitize-Q-Name/) · [Show Selection](/Qlab-Scripts/pt/docs/Show-Selection/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
