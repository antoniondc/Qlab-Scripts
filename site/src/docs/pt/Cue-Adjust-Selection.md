[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Cue Adjust Selection

Altere uma propriedade através de um lote de cues usando o menu de ajuste.

## 🚀 Início rápido

**Seleção** — Pelo menos uma cue. As propriedades disponíveis dependem do tipo de cue.

> [!WARNING]
> Substituir texto ou limpar Notes pode apagar metadados. Salve o texto original antes de prosseguir.

1. Selecione dois testes armados cues.
2. Execute **Cue Adjust Selection**.
3. Escolha **Armed**, então **Disarmed**.
4. Terminar a sessão de ajuste.

**Resultado esperado**

Ambos as cues selecionadas estão desarmados. A cues não selecionado mantém o seu estado.

## Como funciona

O menu pode aplicar várias operações em uma sessão. A opção all-cues expande o escopo para além da seleção original. Faça backup das Notas antes de alterar o texto.

## 🧪 Exemplos e configuração

### Restaurar a seleção de teste

Manter os mesmos dois cues selecionadas. Escolha **Armed** e depois... **Armed** novamente na lista de valores. Confirme ambos os estados no Inspector. Use o menu para escolher Carregar automaticamente ou Continuar o Modo para outras edições.

## 🔗 Recall

**Modo de execução** — Conforme a configuração do workspace.

Fonte do Recall · [Cue Adjust Selection](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Cue%20Adjust%20Selection.applescript)

## Solução de problemas

**O cues inesperado foi alterado.** Verifique se o processamento de todos as cues foi ativado. Restaure o teste workspace antes de continuar.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Cue Adjust Selection](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Cue%20Adjust%20Selection.applescript) | QLab 4 | `Cue/Inspector/Cue Adjust Selection.scpt` |
| [Cue Adjust Selection](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Cue%20Adjust%20Selection.applescript) | QLab 5 | `Cue/Inspector/Cue Adjust Selection.scpt` |

Créditos · Desconhecido

</details>

## Scripts relacionados

[QLab Multi Toggle](/Qlab-Scripts/pt/docs/QLab-Multi-Toggle/) · [Set Color](/Qlab-Scripts/pt/docs/Set-Color/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
