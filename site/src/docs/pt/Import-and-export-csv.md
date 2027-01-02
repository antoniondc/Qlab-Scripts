[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Arquivos](/Qlab-Scripts/pt/docs/Scripts/#arquivos)

# 📁 Import and export csv

Exportar os dados workspace cue como texto separado por vírgula ou separado por tabulação.

## 🚀 Início rápido

**Seleção** — Um workspace salvo. A exportação abrange todo o workspace, independentemente da seleção.

> [!WARNING]
> Ao editar a planilha, preserve os zeros à esquerda e os delimitadores.

1. Executar **Import and export csv**.
2. Escolha **CSV (comma)** ou a opção separada por tabulação.
3. Escolha uma pasta se solicitado e abra o arquivo exportado.

**Resultado esperado**

A exportação contém uma linha de cabeçalho e dados cue incluindo números, tipos, nomes e alvos.

## Como funciona

Apesar do nome Recall, os scripts QLab 4 e 5 atuais só exportam. Editar o arquivo não atualiza o QLab.

## 🧪 Exemplos e configuração

### Manter os zeros iniciais numa folha cue

Dê a um teste cue o número `001` e um nome que contenha uma vírgula. Escolha o resultado separado por páginas. Na janela de importação da planilha, selecione a Página e defina a coluna Número como texto. Verifique o nome ocupa uma célula e o número ainda lê o `001`.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Import and export csv](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Import%20and%20export%20csv.applescript)

## Solução de problemas

**As colunas estão deslocadas.** Importar novamente com o delimitador usado para exportação. Verifique o texto original antes de salvar as edições da planilha.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Import and export csv](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Files/Import%20and%20export%20csv.applescript) | QLab 4 | `Files/Import and export csv.scpt` |
| [Import and export csv](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Files/Import%20and%20export%20csv.applescript) | QLab 5 | `Files/Import and export csv.scpt` |

Créditos · Antonio Nunes, ChatGPT

</details>

## Scripts relacionados

[Bundle organize](/Qlab-Scripts/pt/docs/Bundle-organize/) · [Label files in use](/Qlab-Scripts/pt/docs/Label-files-in-use/) · [Save New Version](/Qlab-Scripts/pt/docs/Save-New-Version/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
