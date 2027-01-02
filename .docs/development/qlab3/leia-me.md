> Registro histórico da Alpha 1. Para instalar a versão atual, consulte a [biblioteca compartilhada](readme.md).

# QLab 3.2.15 • Alpha 1

Fontes experimentais derivadas de Scripts/V4 e dos Recalls compartilhados. Sem instalação automática. Não usar em apresentação. Diferencas.md compara os dicionários por contexto, nome e assinatura. Compilacao.md registra o teste de sintaxe com os termos do aplicativo local em cópias temporárias. O identificador com.figure53.QLab.3 precisa estar registrado para compilar os fontes diretamente.

## Conversão

- O workspace conserva unique id, selected e show mode. O cue conserva uniqueID. A posição usa playback position em vez de playhead. O grupo simultâneo usa fire_all. Para Add Cue, Text e Network passam a Titles e OSC. Validar os nomes aceitos por make type.
- A extensão usada é .cues. Bundle e Cut List deixam de colorir listas. O recolhimento automático foi removido. Os modos de cor, Light, integrated fade e lock fade estão indisponíveis.
- Pendentes contém dois scripts de cor, dois de slices e Undo Go. Este último compila, mas depende de movePlayheadUpASequence, ausente na V3. Também estão separados 13 Recalls, incluindo seis exclusivos da V5.
- A biblioteca experimental procura Script Libraries/Qlab3 dentro de Library, com Applescript Utilities.scpt na raiz e scripts compilados em V3 nas respectivas subpastas. Cue Expiration fica diretamente em V3/Tools junto ao motor Perl. O Manager não foi adaptado. O pacote não inclui o runtime do Logger nem todos os auxiliares externos de mídia e interface.

## Ensaio sugerido

Em uma cópia descartável, com apenas QLab 3 aberto, conferir o workspace e a seleção em Edit Mode. Testar renumeração, grupos e mudança de lista antes de testar playback. Conferir o bloqueio em Show Mode. Validar separadamente criação de Memo, OSC, atalhos da interface, salvamento e monitores. A compilação não confirma os comandos dinâmicos nem o comportamento em execução.
