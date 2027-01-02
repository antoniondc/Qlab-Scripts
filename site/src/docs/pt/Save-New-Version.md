[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Arquivos](/Qlab-Scripts/pt/docs/Scripts/#arquivos)

# 📁 Save New Version

Salve o workspace com um novo nome versionado.

## 🚀 Início rápido

**Seleção** — Um workspace salvo com nome como **Show v1.0**. Não é preciso selecionar cues.

> [!WARNING]
> Confirme que a versão original continua disponível antes de prosseguir com a edição.

1. Use uma cópia descartável.
2. Gravar as edições pendentes, executar **Save New Version** e escolher o incremento menor.
3. Digite **Dress** como o bilhete.

**Resultado esperado**

Procurar **Show v1.1 - Dress** na pasta original. Verifique qual documento está ativo antes de editar.

## Como funciona

O script separa o nome do projeto em um espaço seguido de v, lê os números maiores e menores e adiciona a nota opcional após um hífen espaçado.

## 🧪 Exemplos e configuração

### Start uma revisão importante

De um novo **Show v1.0** copy, escolha a versão principal proposta e inspecione o novo nome de arquivo no Finder. Mantenha a versão antiga até que o novo workspace reabra com sucesso.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Save New Version](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Save%20New%20Version.applescript)

## Solução de problemas

**A nova versão não reabre.** Verifique Finder antes de tentar novamente. A implementação QLab 5 adiciona explicitamente `.qlab4` ao reabrir. Verifique a extensão real do arquivo salvo e abra a cópia correta manualmente.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Save New Version](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Files/Save%20New%20Version.applescript) | QLab 4 | `Files/Save New Version.scpt` |
| [Save New Version](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Files/Save%20New%20Version.applescript) | QLab 5 | `Files/Save New Version.scpt` |

Créditos · Ben Smith

</details>

## Scripts relacionados

[Bundle organize](/Qlab-Scripts/pt/docs/Bundle-organize/) · [Import and export csv](/Qlab-Scripts/pt/docs/Import-and-export-csv/) · [Label files in use](/Qlab-Scripts/pt/docs/Label-files-in-use/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
