[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Arquivos](/Qlab-Scripts/pt/docs/Scripts/#arquivos)

# 📁 AutoSave

Salve o QLab 4 workspace atual e crie um backup cronometrado ao lado dele. Execute o Recall antes de um ensaio ou um lote de edições.

## 🚀 Início rápido

**Seleção** — Não é preciso selecionar cues. O AutoSave usa o workspace atual do QLab 4.

> [!CAUTION]
> O AutoSave salva primeiro as alterações no workspace aberto. Quando o limite de retenção é atingido, o Finder apaga os backups correspondentes mais antigos. Guarde uma cópia independente de cada versão que precisar preservar.

1. Abra uma cópia de ensaio salva em uma pasta com permissão de gravação.
2. Execute **AutoSave** uma vez. Se solicitado, autorize a automação do Finder.
3. No Finder, abra a pasta `backup` ao lado do workspace e verifique o nome do arquivo mais recente.

**Resultado esperado**

A pasta contém uma cópia com o nome, data, hora e extensão original do workspace. O workspace aberto mantém o seu nome original.

## Como funciona

Cada execução salva o workspace, cria a pasta backup, se necessário, e copia o arquivo. O Finder ordena por data de criação os arquivos com o mesmo prefixo e extensão do workspace. O limite padrão é de dez arquivos correspondentes.

## 🧪 Exemplos e configuração

### Verifique um backup antes do ensaio

Para `Opening.qlab4`, um backup pode ser chamado `backup/Opening_20261231-183000.qlab4`. Copie-o para uma pasta de teste separada, abra essa cópia no QLab 4 e verifique uma edição recente. Mantenha o backup original intacto.

### Mantenha 20 ensaios backups em uma pasta separada

O Recall padrão usa as propriedades do script instalado. Para alterá-las, edite uma cópia de **AutoSave.applescript** no Editor Script. Substitua as duas declarações de propriedades existentes perto do topo.

```applescript
property BACKUP_FOLDER_NAME : "rehearsal-backups"
property BACKUP_KEEP_LIMIT : 20
```

Compilar a cópia e testá-la com um workspace de ensaio gravado numa pasta isolada. Execute a cópia editada diretamente. O Recall padrão ainda chama o programa instalado. Verifique se há um arquivo cronometrado no `rehearsal-backups` ao lado do workspace.

Quando aparecer um backup correspondente ao 21o, o Finder apaga o mais antigo. Para restaurar as configurações originais na cópia, use `"backup"` e `10`.

## 🔗 Recall

O [AutoSave](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/AutoSave.applescript) cria um backup por gatilho. O separado **Open** e **Close** helpers referência `AutoSave_DEMO.app`. Verifique essa aplicação e sua localização separadamente antes de usar esses helpers.

## Solução de problemas

- **Nenhum backup aparece.** Verifique se o workspace tem uma localização salva, que o volume está montado e que você pode criar arquivos na pasta pai.
- **Os arquivos mais antigos permanecem.** Verifique permissões de automação Finder e compare o prefixo e extensão do nome do arquivo com o nome do workspace.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminho de instalação</strong></summary>

Arquivos de origem · [QLab 4](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Files/AutoSave.applescript)

Créditos · Antonio Nunes

Arquivo instalado · `Files/AutoSave.scpt`

</details>

## Scripts relacionados

- [Save New Version](/Qlab-Scripts/pt/docs/Save-New-Version/) — Criar uma nova versão workspace.
- [Startup Scripts](/Qlab-Scripts/pt/docs/Startup-Scripts/) — Reveja as ações que são executadas quando um workspace é aberto.

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
