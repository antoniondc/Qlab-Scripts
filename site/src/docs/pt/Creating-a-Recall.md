[Início](/Qlab-Scripts/pt/docs/Home/) › [Sumário](/Qlab-Scripts/pt/) › Desenvolvimento

# 🔗 Criar um Recall

Para uma primeira contribuição, **Set level -3** preset.

1. Copie `Scripts/Recall Script/Set level -2.5.applescript` no seu garfo. Dê o nome da cópia `Set level -3.applescript`. Dê-lhe um novo `SCRIPT_ID`, como o `qlab.recall.set-level-minus-3`. Mantenha o carregador e verificação de versão.
2. Substituir as configurações existentes para a posição da matriz master, delta e modo relativo.

```applescript
set LEVEL_MATRIX_LIST to {{0, 0}}
set LEVEL_DB to -3
set RELATIVE_MODE to true
```

3. Manter o `utils's runRecall("Cue:Inspector:Audio Level:Set Level.scpt")`. Para outra implementação, use o seu caminho instalado com separadores de cólon. Atualize a descrição, dependência e majors suportados.
4. Instale a partir da sua pasta local com os Recalls ativado. O [Import](/Qlab-Scripts/pt/docs/Installation/#recalls-incorporados-no-qlab) a nova fonte. Um - 10 dB master deverá tornar- 13 dB após uma execução. Confirme que uma segunda execução dá - 16 dB.

Escolha um nome de base único para evitar colisões de importação. Inclua uma linha no [script reference page](/Qlab-Scripts/pt/docs/Scripts/) relevante e um resultado de teste no [pull request](/Qlab-Scripts/pt/docs/Contributing/).

## Política de execução

| `EXECUTION_POLICY` | Editar | Mostrar |
|---|---|---|
| `"ALWAYS"` | Sim. | Sim. |
| `"EDIT_ONLY"` | Sim. | Não |
| `"SHOW_ONLY"` | Não | Sim. |
| `"INHERIT"` | Sim. | Só quando o `EDIT_ONLY` é falso |

Uma política omitida herda o `EDIT_ONLY`, cuja biblioteca é falsa. O Recalls individual pode configurá-la como verdadeira. O [Show Mode](/Qlab-Scripts/pt/docs/Show-Mode/) ignora este portal para permitir que você retorne ao Edit Mode.

Para restringir um Recall personalizado, declare `global EDIT_ONLY` e defina `EDIT_ONLY` para `true` antes do envio. Uma política explícita sobrepõe-se a essa opção. Teste ambos os modos numa duplicata, incluindo uma execução bloqueada que deixa o workspace intocado.
