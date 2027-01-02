[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Controle](/Qlab-Scripts/pt/docs/Scripts/#controle)

# 🎛️ Record Logic

Envie o atalho de registro para Logic Pro e retorne o foco para QLab.

## 🚀 Início rápido

**Seleção** — Não é preciso selecionar nada no QLab. Use um projeto de teste do Logic com a entrada correta e a faixa armada para gravação.

> [!WARNING]
> O script envia um atalho de teclado. Confira qual janela está em foco e as permissões de Acessibilidade no Mac de teste.

1. Permitir acesso à Acessibilidade e Automação.
2. Abra o projeto Lógico e acionar **Record_logic** Uma vez.
3. Inspecione o transporte Lógico.

**Resultado esperado**

A lógica recebe o atalho de registro se sua janela vier para a frente. Confirme a gravação em Lógica antes de prosseguir.

## Como funciona

O script ativa Logic Pro X e envia a chave R através de Eventos do Sistema. O resultado depende dos comandos chave da Logic e do estado de transporte.

## 🧪 Exemplos e configuração

### Verifique um atalho de gravação

Verifique se o R invoca Gravar na Lógica. Grave uma pequena tomada de ensaio, pare- a na Lógica e inspeccione a nova região. Este Recall não tem nenhum seletor de faixas. Escolha a faixa na Lógica.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Record_logic](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Record_logic.applescript)

## Solução de problemas

**Nada grava.** Verifique o foco, as atribuições de chaves, as permissões de registro e entrada. Evite gatilhos repetidos durante a solução de problemas.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Record_logic](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Control/Applications/Logic%20Pro/Record_logic.applescript) | QLab 4 | `Control/Applications/Logic Pro/Record_logic.scpt` |
| [Record_logic](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Control/Applications/Logic%20Pro/Record_logic.applescript) | QLab 5 | `Control/Applications/Logic Pro/Record_logic.scpt` |

Créditos · Desconhecido

</details>

## Scripts relacionados

[Media player control](/Qlab-Scripts/pt/docs/Media-player-control/) · [Show Logger](/Qlab-Scripts/pt/docs/Show-Logger/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
