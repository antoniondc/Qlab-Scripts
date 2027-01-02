# QLab Remote

Acompanhe o workspace selecionado pelo navegador ou compartilhe controles específicos com outro operador.

## Primeiro acesso

Use uma cópia de ensaio e comece no próprio Mac. O tráfego HTTP não é criptografado. Use apenas uma rede privada de confiança e configure senhas diferentes para **Monitor** e **Control**.

1. No macOS 13 ou superior, mantenha `QLab Remote.app` na pasta `Tools/QLabRemote`, junto de `Engine` e `Web`. Preserve também `Tools/Shared`. O serviço requer Python 3.9 ou superior.
2. Abra o workspace no QLab e selecione-o em **Engine**. Se houver cópias com nomes parecidos, confira o UUID.
3. Para acessar no próprio Mac, selecione `127.0.0.1`. Para outro dispositivo na mesma rede, escolha **Auto** ou o IP privado do Mac. Sem um endereço adequado, o modo automático permite apenas acesso local.
4. Em **Access**, defina as duas senhas. A senha OSC do QLab é independente. Clique em **Start / Open**. Depois de trocar de rede ou senha, use **Restart**.
5. Entre como **Monitor** e confira se a página acompanha a mudança de cue sem enviar GO. Ao terminar, use **Stop**.

![Interface do QLab Remote](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Gravacao-232606.gif)

## Compartilhar uma aba

Em **Access**, libere apenas as abas necessárias. Teste o convite em uma sessão separada do navegador.

| Perfil | Uso |
|---|---|
| Monitor | Acompanhar o show sem alterar a seleção ou o playhead. |
| Aba individual | Selecionar Projection ou Volume, escolher View ou Edit e usar Copy link. |
| Control | Enviar comandos e editar cues. Confira o workspace e as saídas antes de operar. |

Trate o link como uma credencial. Um convite de controle permite disparar cues e usar Seek e Panic. Um link de edição permite alterar saídas ou a mixagem. O bloqueio da tela evita toques acidentais. Para retirar a edição, escolha **View** ou **Blocked**. Reiniciar o serviço invalida os convites e encerra as sessões.

## Solução de problemas

- **Só funciona no Mac.** Confira o IP em Engine. Reinicie após mudar de rede e use o novo endereço e a porta.
- **O painel parou de atualizar.** Confira o UUID, a permissão OSC View e a senha do workspace.
- **Controles desativados.** Verifique o perfil, a permissão da aba e o bloqueio. O transporte é restrito no Mac de backup. Ensaie a transferência em simulação.

Execute `./remote status` em `Tools/QLabRemote` para consultar o estado local. Consulte o [guia de redundância A/B](https://github.com/antoniondc/Qlab-Scripts/blob/master/Tools/QLabRemote/Docs/Redundancia.md), o [Show Logger](Show-Logger) e os [controles do playhead](Playhead).
