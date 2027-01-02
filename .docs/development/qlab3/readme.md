# QLab 3.2.15 — Alpha 1

Ponto de retomada da conversão a partir da V4.7. Base do repositório em `92d939e`. A versão ainda precisa de ensaio no QLab 3. O Manager continua sem suporte à instalação da Alpha.

## Arquivos

Os três documentos originais usam caminhos relativos ao pacote Alpha 1. No repositório, a correspondência é a seguinte.

| Caminho no pacote | Local no repositório |
| --- | --- |
| V3 | [44 ações e dois auxiliares](../../../Scripts/V3) |
| Applescript Utilities.applescript | [Biblioteca experimental](../../../Dev/QLab3/Applescript%20Utilities.applescript) |
| Recall Script | [93 Recalls](../../../Dev/QLab3/Recall%20Script) |
| Pendentes | [5 ações e 13 Recalls fora do conjunto de teste](../../../Dev/QLab3/Pendentes) |

Consulte as [notas da Alpha](leia-me.md), o [mapa dos dicionários](diferencas.md) e o [resultado por arquivo](compilacao.md). Os fontes da Alpha usam a pasta de instalação `Qlab3`. Mantenha a biblioteca e os Recalls compartilhados da V4 e V5 intactos.

## Próximos testes

- [ ] Compilar pelo identificador com o QLab 3.2.15 registrado e testar a biblioteca isolada em uma cópia do workspace.
- [ ] Validar seleção, modos Edit e Show, grupos, posição de reprodução e salvamento em .cues.
- [ ] Verificar os auxiliares externos, o Logger e o Cue Expiration antes de habilitar monitores.
- [ ] Revisar Set Color e SET COLOR BY TYPE sem `q color`, Devamp Beat Grid e Marker Tools sem `slice markers`, e Undo Go sem `movePlayheadUpASequence`. Undo Go compilou, mas o comando não consta no dicionário.
- [ ] Revisar os 13 Recalls pendentes e integrar a instalação da V3 ao Manager.
