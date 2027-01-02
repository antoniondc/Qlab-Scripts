[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Reveal target audio file in finder

Localize o arquivo por trás de uma cue no Finder.

## 🚀 Início rápido

**Seleção** — Uma cue vinculada a um arquivo ou uma cue Fade, Start, Stop, GoTo, Target, Load ou Devamp que aponte diretamente para ela.

> [!WARNING]
> A busca segue apenas um alvo. Para uma cadeia mais longa, selecione diretamente a cue de mídia.

1. Selecione uma cue de áudio.
2. Executar **Reveal target audio file in finder**.
3. Compare o arquivo realçado com o alvo no QLab.

**Resultado esperado**

Finder revela o arquivo referenciado se ele existe e é acessível.

## Como funciona

O script usa o último cue selecionada. Ele verifica o arquivo diretamente e pode seguir um link para um alvo de mídia suportado. Uma entrada ao vivo pode não ter nenhum arquivo.

## 🧪 Exemplos e configuração

### Procurar um arquivo de uma cue Start

Selecione uma cue Start segmentando uma cue de áudio. Execute o mesmo Recall e compare o caminho Finder com o obtido a partir da cue de áudio. Não são necessárias configurações de script.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Reveal target audio file in finder](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Reveal%20target%20audio%20file%20in%20finder.applescript)

## Solução de problemas

**O Finder não abre.** Selecione a cue mídia diretamente, verifique o seu alvo do arquivo e monte o volume de origem.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Reveal target audio file in finder](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Basics/Reveal%20target%20audio%20file%20in%20finder.applescript) | QLab 4 | `Cue/Inspector/Basics/Reveal target audio file in finder.scpt` |
| [Reveal target audio file in finder](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Basics/Reveal%20target%20audio%20file%20in%20finder.applescript) | QLab 5 | `Cue/Inspector/Basics/Reveal target audio file in finder.scpt` |

Créditos · Ben Smith (adaptado e refactorado por Antonio)

</details>

## Scripts relacionados

[QLab Multi Toggle](/Qlab-Scripts/pt/docs/QLab-Multi-Toggle/) · [Re-Target Files](/Qlab-Scripts/pt/docs/Re-Target-Files/) · [Set Color](/Qlab-Scripts/pt/docs/Set-Color/) · [Skip Disarmed Cues](/Qlab-Scripts/pt/docs/Skip-Disarmed-Cues/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
