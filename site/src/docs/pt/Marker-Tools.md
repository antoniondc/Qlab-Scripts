[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Marker Tools

Exportar, importar ou deslocar marcadores slice em uma cue de áudio ou vídeo. Comece com uma exportação para que você tenha um registro das posições originais e contagens de reprodução.

## 🚀 Início rápido

**Seleção** — Exatamente uma cue Audio ou Video. Para exportar marcadores existentes, escolha uma cue com slices.

> [!WARNING]
> Import substitui a lista de marcadores. Clear remove todos os marcadores. Antes de editar, exporte para um novo arquivo. O CSV contém apenas posições e contagens de reprodução.

1. Em Edit Mode, pare e descarregue a cue selecionada. Acione **Marker Tools**.
2. Escolha **Export CSV**. As operações CSV requerem Python 3 para executar `ShowControl.py`.
3. Salve em um arquivo novo e abra-o em um editor de texto.

**Resultado esperado**

A primeira linha lê `ms,playCount`. Cada marcador tem uma linha com o seu tempo em milissegundos e a sua contagem de reprodução. A exportação deixa a cue inalterada.

## Como funciona

Para as edições de marcadores, reveja o nome da cue e as contagens de marcadores antigas e novas antes de escolher **Apply**. O script verifica o workspace, seleção, estado da cue, intervalo de tempo, taxa e marcadores originais novamente antes de escrever.

## 🧪 Exemplos e configuração

### Mover cada marcador 250 ms mais tarde

Em uma cópia de ensaio, selecione uma cue com marcadores e gatilho **Marker Tools**. Escolha **Offset**, digite `250` em **Offset (ms)**, reveja a contagem de marcadores e clique **Apply**. Um marcador a 1.000 ms move-se para 1.250 ms. A contagem do jogo permanece a mesma. Todas as posições devem permanecer dentro da cue.

### Importar dois marcadores

Use até 2.000 marcadores. Digite milissegundos inteiros positivos em ordem estritamente crescente, após o início da cue e antes de seu fim. Use um inteiro positivo para a contagem de reprodução ou `-1` para loops infinitos.

Use uma cue que começa em zero e termina após 3,5 segundos. Salve o seguinte texto como um arquivo CSV, escolha **Import CSV** e selecione o arquivo.

```csv
ms,playCount
1000,1
3500,2
```

Após a aplicação, verificar os marcadores em 1,0 e 3,5 segundos com contagem de jogo de um e dois.

### Criar uma linha do tempo de referência

Use os dois marcadores do exemplo de importação e defina a taxa de reprodução da cue para 1. **Markers to Memos**, substituir `Mark` por `Verse` em **Memo prefix** e clique **Apply** após a revisão da operação. Verifique a linha do tempo desarmada para **Verse 1** e **Verse 2** em 1,0 e 3,5 segundos em relação ao início da cue.

## 🔗 Recall e ações

Um [Marker Tools](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Marker%20Tools.applescript) Recall abre um menu.

| Ação | Resultado |
|---|---|
| **Export CSV** | Salvar posições e contar jogos. |
| **Import CSV** | Substituir os marcadores actuais de um arquivo. |
| **Offset** | Desloque todos os marcadores por um número de milissegundos. |
| **Clear** | Remova todos os marcadores após a confirmação. |
| **Beat Grid** | Abre o [Devamp Beat Grid](/Qlab-Scripts/pt/docs/Devamp-Beat-Grid/). |
| **Markers to Memos** | Criar uma linha do tempo de referência desarmada. Isto requer marcadores existentes e uma taxa de reprodução de 1. |

## Solução de problemas

- **Uma compensação é rejeitada.** Verifique o primeiro e o último deslocamento de vezes contra os limites da cue.
- **O cue mudou.** Selecione a cue original, pare e descarregue-o, em seguida, execute o Recall novamente. Mantenha o mesmo workspace na frente até que você termine.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminho de instalação</strong></summary>

Arquivos de origem · [QLab 4](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Marker%20Tools.applescript) · [QLab 5](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Marker%20Tools.applescript)

Créditos · Antonio Nunes

Arquivo instalado · `Tools/Marker Tools.scpt`

</details>

## Scripts relacionados

- [Devamp Beat Grid](/Qlab-Scripts/pt/docs/Devamp-Beat-Grid/) — Trabalha com uma grelha de batida.
- [Loop Cue](/Qlab-Scripts/pt/docs/Loop-Cue/) — Reveja o comportamento do loop.

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
