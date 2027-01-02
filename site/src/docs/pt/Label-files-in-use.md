[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Arquivos](/Qlab-Scripts/pt/docs/Scripts/#arquivos)

# 📁 Label files in use

Rótulo de mídia referenciada em Finder de um QLab 4 workspace.

## 🚀 Início rápido

**Seleção** — Arquivos de áudio e vídeo do workspace. A seleção de cues individuais não limita a operação.

> [!WARNING]
> A operação altera os metadados do Finder nos arquivos referenciados. Verifique primeiro se a mídia é compartilhada.

1. Abra um teste workspace contendo cópias de mídia.
2. Executar **Label files in use** da biblioteca QLab 4.
3. Escolha uma cor e verifique Finder.

**Resultado esperado**

Arquivos Audio e Video acessíveis referenciados recebem o rótulo Finder escolhido.

## Como funciona

O script define o índice de etiquetas Finder de cada arquivo. A alteração é visível para outros projetos usando o mesmo arquivo.

## 🧪 Exemplos e configuração

### Marcar a mídia de um projeto de teste

Escolha **Green** e inspeccione uma gravação referenciada e um arquivo não relacionado. Somente o arquivo referenciado deve ser alterado. **No color** limpa o rótulo e não pode recuperar o seu valor anterior.

## 🔗 Recall

Execute a implementação do QLab 4 diretamente. O pacote não inclui um Recall para este script.

## Solução de problemas

**Um rótulo não mudou.** Verifique se o alvo existe, o volume é gravável e a automação Finder é permitida.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Label files in use](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Files/Label%20files%20in%20use.applescript) | QLab 4 | `Files/Label files in use.scpt` |

Créditos · Ben Smith

</details>

## Scripts relacionados

[Bundle organize](/Qlab-Scripts/pt/docs/Bundle-organize/) · [Import and export csv](/Qlab-Scripts/pt/docs/Import-and-export-csv/) · [Save New Version](/Qlab-Scripts/pt/docs/Save-New-Version/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
