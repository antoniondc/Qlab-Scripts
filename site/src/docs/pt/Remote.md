[Início](/Qlab-Scripts/pt/docs/Home/) › [Aplicativos](/Qlab-Scripts/pt/docs/Home/#aplicativos)

# 🖥️ QLab Remote

Siga o workspace selecionado de um navegador ou dê acesso ao operador a controles específicos.

## 🚀 Início rápido

**Seleção** — Para o primeiro teste, use um workspace de ensaio e um navegador no mesmo Mac.

> [!WARNING]
> Use uma rede privada de confiança e defina as duas senhas. O tráfego HTTP não é criptografado. Comece pelo perfil Monitor.

1. No macOS 13 ou posterior, mantenha o `QLab Remote.app` dentro do `Tools/QLabRemote` com `Engine`, `Web` e a pasta `Tools/Shared` adjacente. O motor precisa do Python 3.9 ou posterior.
2. Abra o workspace no QLab. Inicie o aplicativo e selecione o workspace em **Engine**. Verifique o seu UUID se duas cópias têm nomes semelhantes.
3. Para um teste neste Mac, selecione `127.0.0.1`. Para outro dispositivo na mesma rede confiável, use **Auto** ou selecione o endereço de rede privado do Mac. Se o modo Auto não encontrar um endereço adequado, o acesso fica restrito ao próprio Mac.
4. Em **Access**, configure as senhas de controle e monitoramento. Estas são separadas da senha QLab OSC. Escolha **Start / Open**. Use **Restart** depois de alterar senhas ou redes.
5. Entre como **Monitor**. Verifique o nome do workspace e siga uma mudança de cue feita pelo operador. Use **Stop** quando a sessão terminar.

**Resultado esperado**

O navegador mostra o workspace escolhido. O monitor segue as alterações sem enviar um GO.

![QLab Remote in use](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Gravacao-232606.gif)

## Como funciona

O motor conecta-se ao QLab e serve a interface do navegador. O acesso do navegador e o código QLab OSC são independentes.

## 🧪 Exemplos e configuração

### Partilhar uma visão com a gestão de fases

Em **Access**, habilite a visualização apenas para as abas necessárias. Abra uma sessão de navegador separada como **Monitor**. Compare as abas visíveis com as permissões que você selecionou.

| Audiência | Acesso | O que verificar |
|---|---|---|
| Gestão de fases | Monitor | Somente as abas permitidas devem aparecer. Navegar deve deixar a seleção QLab e playhead inalterada. |
| Projecção ou operador de som | Página única | Selecione Projeção ou Volume, escolha Exibir ou Editar e use o link Copiar. Teste o link em um navegador separado. |
| Mostrar operador | Controle | Permite comandos e edições cue. Verifique o workspace ativo e as saídas antes de enviar comandos. |

**Tratar um convite como uma credencial.** Uma ligação Mostrar com o Controlo pode ativar a cues, o Seek e o Panic. Uma ligação Editar pode alterar a saída ou misturar sem a senha do Controlo. O bloqueio na tela só impede a entrada acidental. Mude a página para Ver ou Bloquear para remover a edição ou reinicie o motor para invalidar os convites e as sessões finais.

Use uma rede privada confiável. O tráfego HTTP não está criptografado. Se ambas as senhas estiverem em branco, a página de login oferece uma escolha de perfil.

## Solução de problemas

- **Só funciona no Mac.** Verifique o endereço encadernado no motor. Reinicie após a mudança de Wi-Fi ou Ethernet e use o novo endereço e porta.
- **O dashboard abre mas não atualiza.** Confirme o acesso de visualização UUID, QLab OSC selecionado e o código workspace. O login remoto e as permissões QLab são independentes.
- **Os controles estão desativados.** Verifique o perfil de login, permissão de tabulação e bloqueio. O transporte é restrito na máquina backup. Ensaie o backup B em simulação antes de testar qualquer transferência.

Para uma verificação de status local, execute `./remote status` em `Tools/QLabRemote`. Veja o [engine guide](https://github.com/antoniondc/Qlab-Scripts/blob/master/Tools/QLabRemote/README.md) e [A/B guide in Portuguese](https://github.com/antoniondc/Qlab-Scripts/blob/master/Tools/QLabRemote/Docs/Redundancia.md).

## 🛠️ Arquivos de origem e créditos

[Application source and documentation](https://github.com/antoniondc/Qlab-Scripts/tree/master/Tools/QLabRemote)

## Scripts relacionados

[Show Logger](/Qlab-Scripts/pt/docs/Show-Logger/) · [Playhead controls](/Qlab-Scripts/pt/docs/Playhead/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
