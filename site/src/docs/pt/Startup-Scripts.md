[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Startup Scripts

Execute uma sequência de arquivos workspace cues ou script de uma configuração Memo.

## 🚀 Início rápido

**Seleção** — Um workspace de ensaio salvo com uma lista chamada **Script Files**. Não é preciso selecionar cues.

> [!WARNING]
> RUN pode iniciar cues ou executar arquivos. Revise cada linha ativa antes de habilitar a inicialização automática.

1. Use as configurações CONFIG abaixo em Edit Mode.
2. Executar **Startup Scripts** para criar ou revelar o Memo de configuração.
3. Adicione uma entrada de teste inofensiva e mude para executar antes de testar.

**Resultado esperado**

O item de teste é executado uma vez. Confirme que funciona manualmente antes de atribuir o Recall como o workspace aberto cue.

## Como funciona

O programa lê primeiro o memorando de configuração e pode voltar para as Notas da cue inicial. O intervalo separa as solicitações iniciais sem esperar pela conclusão. O `STARTUP_LIST_NAME` continua a ser um apelido legado.

## 🧪 Exemplos e configuração

### Start um ensaio cue

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Startup Scripts**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set STARTUP_MODE to "CONFIG"
set TARGET_LIST_NAME to "Script Files"
set STARTUP_INTERVAL to 0.2
```

Abra o Memo numerado `Startup Scripts|Config`. Digite `START:: 101` em Notas depois de confirmar que cue 101 é seguro. Mude `STARTUP_MODE` para `"RUN"`, compile e execute. Prefixe a linha com `--` e verifique se ela não é mais executada. Use um número `START::` cue ou o caminho do script `FILE::` por linha.

## 🔗 Recall

**Modo de execução** — Edit Mode ou Show Mode.

Fonte do Recall · [Startup Scripts](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Startup%20Scripts.applescript)

Configurações predefinidas

- `STARTUP_MODE` = `"RUN"`

## Solução de problemas

**O memorando não aparece.** Verifique Edit Mode, a lista de destino e o número reservado. Uma configuração existente deve ser um memorando.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Startup Scripts](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Startup%20Scripts.applescript) | QLab 4 | `Tools/Startup Scripts.scpt` |
| [Startup Scripts](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Startup%20Scripts.applescript) | QLab 5 | `Tools/Startup Scripts.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Cue Expiration](/Qlab-Scripts/pt/docs/Cue-Expiration/) · [Show Selection](/Qlab-Scripts/pt/docs/Show-Selection/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
