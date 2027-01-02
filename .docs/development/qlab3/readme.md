# QLab 3.2.15 — biblioteca compartilhada

A partir das Utilities 1.24.0, as três versões usam a mesma [biblioteca](../../../Scripts/Applescript%20Utilities.applescript) e os mesmos [106 Recalls](../../../Scripts/Recall%20Script). A propriedade `QLAB_COMPATIBILITY` indica em quais versões cada Recall tem uma ação correspondente. A V3 continua experimental.

| Versões | Recalls |
| --- | ---: |
| 3, 4 e 5 | 92 |
| 3 e 4 (AutoSave) | 1 |
| 4 e 5 | 7 |
| Apenas 5 | 6 |

## Instalação e migração

Use o Manager 0.1.29 ou prepare os arquivos manualmente. A versão empacotada anteriormente não inclui o novo destino da V3. Em `~/Library/Script Libraries/Qlab/`, use `Applescript Utilities.scpt` e `Recall Script/` na raiz. Compile as [44 ações da V3](../../../Scripts/V3) em `V3/`, preservando as subpastas. V4 e V5 mantêm seus diretórios. A V3 não usa a instalação antiga sem subpastas.

Nos Script Cues da Alpha 1 que ainda apontam para `Qlab3`, copie o código do Recall compartilhado correspondente e preserve as opções locais. A atualização dos fontes não modifica os workspaces existentes. O Manager 0.1.29 inclui suporte experimental ao workspace 3.2.15 com backup .cues. O filtro de compatibilidade foi testado com os 106 Recalls. Ainda falta o ensaio em um workspace real. O runtime do Show Logger não é instalado para V3.

## Validação offline

| Dicionário | Utilities | Ações | Recalls | Compilações aprovadas |
| --- | ---: | ---: | ---: | ---: |
| 3.2.15 | 1 | 44 | 93 | 138 |
| 4.7 | 1 | 49 | 100 | 150 |
| 5.6.5 | 1 | 47 | 105 | 153 |

O teste usou cópias temporárias com o caminho do aplicativo correspondente. O catálogo verifica os alvos por versão. Os testes de resolução e AutoSave ficam em [test_shared_library.py](../../../.tests/applescript/test_shared_library.py). O [teste do Manager](../../../.tests/apps/manager/shared-library.sh) instala ações de exemplo em uma pasta temporária na ordem V4, V3, V5 e V3.

## Histórico

A [Alpha 1](leia-me.md) e seu [relatório de compilação](compilacao.md) registram o estado anterior à unificação. Consulte o [mapa dos dicionários](diferencas.md) e as [cinco ações pendentes](../../../.dev/QLab3/Pendentes/V3). Os 13 Recalls sem suporte à V3 continuam nos fontes compartilhados com suas versões originais.

## Próximos testes

- [ ] Compilar pelo identificador com o QLab 3.2.15 registrado e testar a biblioteca compartilhada em uma cópia do workspace.
- [ ] Validar seleção, modos Edit e Show, grupos, posição de reprodução e salvamento em .cues.
- [ ] Verificar os auxiliares externos, o Logger e o Cue Expiration antes de habilitar monitores.
- [ ] Revisar Set Color e SET COLOR BY TYPE sem `q color`, Devamp Beat Grid e Marker Tools sem `slice markers`, e Undo Go sem `movePlayheadUpASequence`. Undo Go compilou, mas o comando não consta no dicionário.
- [ ] Ensaiar a instalação completa da V3 e revisar os 13 Recalls ainda sem suporte.
