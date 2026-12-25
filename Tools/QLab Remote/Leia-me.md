# QLab iPad

Abra o QLab e o Open Stage Control no Mac. No launcher, selecione QLab-iPad.json em load, 53001 em osc-port e 8080 em port. Inicie o servidor e execute Ponte QLab.command uma vez. O Python 3 usa apenas a biblioteca padrão. Deixe o Terminal aberto. No Safari do iPad, abra http://IP-DO-MAC:8080 em uma rede de confiança. O transporte está disponível a todos os clientes conectados.

- SHOW mostra a lista com grupos expandidos. Toque no cue para mover a posição de reprodução. O cue em azul é o destino de GO. As notas ficam abaixo. As setas ao lado da lista alternam listas. As verticais movem o cursor.
- UNDO GO executa o único Script armado de nome Undo Go nos Carts do workspace. Confira o destino em CONFIG. Scripts que usam front workspace ou selected cues dependem também do foco e da seleção no Mac.
- ACTIVE CUES mostra execução e pausa.
- SCRIPT CART usa linhas, colunas e cores do QLab. Toque duas vezes no mesmo item em até 1,6 s. Memorandos e itens desarmados são informativos.
- PROJECTORS depende de mapeamento manual em regioes.json. Mantenha vazio até conferir os índices no workspace.
- CONFIG seleciona workspace e alterna entre toque para mover o cursor e somente rolagem. O workspace, a lista e essa opção são compartilhados. Ao reiniciar, o toque volta a mover o cursor.

Uma sessão sem senha exige View para leitura, Control para transporte e Edit para alterações de vídeo. Não exponha o servidor à internet. Para restaurar a versão anterior, use os arquivos da pasta v1 junto com remoto.py e regioes.json.
