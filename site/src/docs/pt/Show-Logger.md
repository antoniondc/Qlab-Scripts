[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Show Logger

Grave um ensaio, compare os horários da cena e investigue uma cue perdido sem repetir a mídia.

## 🚀 Início rápido

**Seleção** — Um workspace salvo no QLab 3.2.15, 4.7 ou 5 com OSC local habilitado.

> [!WARNING]
> Os relatórios podem conter detalhes do workspace e notas privadas da sessão. Revise-os antes de compartilhar.

1. Salve o workspace e habilite o OSC local na porta TCP `53000` em `127.0.0.1`. No QLab 5, permita o acesso View.
2. Instale o runtime da sua versão pelo [Manager](/Qlab-Scripts/pt/docs/Manager/) 0.1.30 ou posterior. Para instalação avulsa no QLab 3, instale Utilities 1.24.0 ou posterior e execute `./Instalar.command 3` na pasta do Logger. Use `./Configurar\ Workspace.command 3` para adicionar os seis Recalls no modo Edit sem cues ativas. Use 4 para o QLab 4. A versão padrão é 5. Mantenha as instalações gerenciadas pelo Manager.
3. Execute **Show Logger - Start**, reproduza uma cue por alguns segundos e confira **Report**. O QLab 3 e o 4 consultam as cues ativas a cada 250 ms. Os horários de início e fim são estimados. Cues curtas podem passar despercebidas e o GO não é registrado. Para gravar diretamente pelo Terminal no QLab 3, use `./Iniciar.command --qlab-version 3`.
4. Executar **Marker** em uma mudança de cena. Use **Status** para atualizar o resumo da sessão. Executar **Stop** e esperar pelo HTML final e timing CSV em **Show Logs** ao lado do projeto salvo.
5. Abre o HTML. A repetição começa pausada. Carregue em **K** para jogar, então clique **Sequence** para abrir **Timeline** Inspeccionar os eventos subjacentes.

**Resultado esperado**

O relatório HTML e o temporizador CSV aparecem em **Show Logs** ao lado do projeto após a finalização. Verifique um evento gravado, não apenas a conexão.

## Como funciona

O gravador segue um workspace por UUID. O replay HTML exibe eventos gravados sem enviar comandos para QLab.

## 🧪 Exemplos e configuração

### Medir a duração de uma cena com dois marcadores

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Show Logger - Marker**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set LOG_ACTION to "marker"
set LOG_LABEL to "Act 1 START"
```

Utilização **Show Logger - Marker**. Duplique o Recall configurado e alterar o segundo rótulo para `"Act 1 END"`. Ativar o par nos limites da cena e, em seguida, gerar um relatório. Comparar a seção medida entre as corridas.

**Status escreve para o workspace.** Ele localiza o grupo pelo número cue `LOG.History` mesmo que você o mova ou mude o nome. Mantenha esse número único. Se o grupo estiver faltando, o status cria- o em **Script Files**, criando a lista se necessário. Evite listas duplicadas com esse nome. As atualizações repetidas reutilizam o Memo da sessão e deixam o nome do Estado cue intacto. A ferramenta [Show Selection](/Qlab-Scripts/pt/docs/Show-Selection/) separada usa o `CAST.Current` para o elenco atual.

Um título de memorando mostra `YY/MM/DD - HH:MM:SS` com duração arredondada. As linhas de relatório retêm milissegundos. Use **SHOW START** e **SHOW END** para medir o desempenho dentro de uma gravação mais longa. **Act 1 START** com **Act 1 END** para medir essa seção. Reutilizar rótulos entre as execuções para comparar splits. Um início de partida em falta deixa a duração desconhecida.

### Alternativa pelo Terminal

Para uma sessão sem o operador cues, abra o `Tools/QLabLogger/Iniciar.command`, selecione o workspace e digite uma nota seguida do Return para adicionar um marcador. Verifique se um teste cue produz eventos de início e paragem. Pressione Control+C para terminar. Olhe para **Show Logs** ao lado do projeto, ou `~/Documents/QLab Logs` se esse destino não estiver disponível. Para um workspace protegido, execute o seguinte da pasta de ferramentas e digite o código de acesso na linha de comandos oculta.

```sh
python3 Engine/logger.py --workspace UUID --passcode
```

Para captura opcional MIDI, listar entradas com `swift Native/midi.swift` e passar o índice escolhido para o gravador com `--midi 0` para a primeira entrada.

## Reveja a gravação

O botão principal é lido **Sequence** em Repetir e **Events** na linha do tempo detalhada. Clique nele para alternar as vistas. **Timeline** tab segue a sequência filtrada em ordem de tempo. **Triggers** isola as ações gravadas, como GO, aciona as mensagens e o controle elegível cues quando disponível. Um gatilho sozinho não pode estabelecer quem carregou em um botão. **Workspace** mostra a hierarquia cue gravada quando disponível.

![Replay with the second GO and active audio in the example session](/Qlab-Scripts/images/show-logger-replay.png)

### Timeline e Events

A **Timeline** a seguir para cima **Events** identifica a tabela detalhada. Leia o número do evento, relógio local de 24 horas, tempo decorrido, fonte, evento, cue e detalhes juntos. A GO pode iniciar um controle cue que tem como alvo uma cue de áudio- Procurem a cue de áudioA própria `cue/start` e `cue/stop` verificar a sua atividade notificada. A playhead A mudança só lhe diz onde se encontra a próxima cue foi posicionado. cues As associações de marcadores mais antigas rotuladas como prováveis são estimativas.

![Timeline with the Events button and chronological cue activity](/Qlab-Scripts/images/show-logger-timeline.png)

| Predefinição | Use-o para inspecionar |
|---|---|
| Essencial | Mostrar os marcos, as ações- chave e o Wait inicia e pára |
| Mídia | Atividade e objectivos dos meios de comunicação social |
| Controlos | Cues e comandos que operam o show |
| Diagnósticos | Eventos de saúde e conexão do gravador |
| Tudo | O fluxo completo de eventos, incluindo mensagens técnicas |

Ambas as visões compartilham filtros e modo compacto. Estreite um preset por fonte, evento, tipo de cue ou texto de pesquisa. O navegador se lembra das opções por preset onde o armazenamento local está disponível. Clique no **Events** contagem para retornar a Tudo. A contagem mostra todos os eventos correspondentes imediatamente, mesmo enquanto a tabela carrega linhas em lotes. O modo compacto mantém linhas em uma altura fixa e esconde controles extras. Restaure controles para expandir o texto selecionado ou escolha uma lista workspace manualmente.

### Navegação

| Gestura | Linha de Tempo Detalhada | Repetir |
|---|---|---|
| ← / → | Previous ou próximo pino, incluindo pinos de pânico e falha | Previous ou GO seguinte |
| ↑ / ↓ | Passo através de linhas visíveis | Passo através de entradas individuais |
| Espaço ou K | — | Reproduzir ou pausar |
| J / L | — | Para trás ou para a frente dois segundos |
| Shift + ← / → | — | Diminuir ou aumentar a velocidade |
| Shift-drag na barra deslizante | Selecione um intervalo de tempo | Selecione um intervalo de tempo |
| Shift + Opção-drag | Ajustar a seleção para eventos | Mova-se lentamente para posicionamento preciso |
| Shift-duplo-clique na barra deslizante | Limpar o intervalo | Limpar o intervalo |

Passe por cima de pinos próximos para escolher um pelo nome e hora. Clique duas vezes na barra deslizante ou duração da sessão para inserir o tempo decorrido ou local dentro dos limites exibidos. Esfregando durante o currículo de reprodução quando você libera a barra. Esfregando enquanto pausada mantém a repetição pausada.

Na tabela detalhada, clique em Shift ou arraste para selecionar um intervalo e clique em Comando para alternar linhas individuais. Comando+A seleciona linhas visíveis. Escape limpa a seleção mantendo o tempo atual. Comando+Z desfaz o filtro e as alterações de seleção. Shift+Command+Z refaz.

### Ler o Workspace

Os contadores GO e PANIC seguem as ações gravadas. A barra lateral rastreia o áudio ativo e parou recentemente. **◆ Playhead** identifica a última posição comunicada, **GO** marca o último GO e **▶** mostra a atividade. Se nenhuma posição foi gravada, o playhead pode ser desconhecido. Auto segue a lista de cues. Use o menu lista para inspecionar uma lista diferente.

Ler o número, tipo, cue, destino, pré- espera, duração, pós- espera e continuar na ordem cue. A indentação mostra o membro do grupo. As cores Cue e o sombreamento desarmado reflectem a versão gravada. Uma seta para baixo significa auto- continuação e uma seta marcada significa seguir automaticamente. Uma duração aproximada carrega o valor . A reprodução infinita usa o valor . E os valores indisponível usam um traço.

### Cues Group

![Five group modes with their child cues, saved targets and playhead in a demo workspace](/Qlab-Scripts/images/show-logger-workspace.png)

Clique em uma linha Group para colapsar ou expandir seus filhos. Com a linha focada, use Return ou Space. O contorno envolve todo o grupo. **Continue** mostra o modo de grupo salvo ao lado de qualquer seta de continuação. **Target** fica disponível para cue e referências de arquivos. Compare os dois grupos azuis no exemplo.

| Modo | Contorno | O que acontece em GO |
|---|---|---|
| Linha temporal | Verde, quadrado | As cues filhas começam juntas, sujeitas à espera. |
| Lista de Reprodução | Laranja, quadrada | As cues filhas reproduzem em sequência de acordo com as configurações da lista de reprodução. |
| Start primeiro e digite | Azul, arredondado | A primeira criança começa e o playhead se move para o grupo. |
| Start primeiro | Azul, quadrado | O primeiro filho começa e o playhead passa pelo grupo. |
| Start aleatório | Roxo, quadrado | QLab escolhe uma criança aleatoriamente. |

Repetir os eventos gravados. Ele não executa a lógica da lista de reprodução ou desenha uma nova escolha aleatória. Veja o [QLab Group cue reference](https://qlab.app/docs/v5/fundamentals/group-cues/).

Relatos mais antigos podem não ter modos de grupo. **Mode unknown** preserva essa incerteza. Nos arquivos reconstruídos, **≈** antes de um modo indicar os valores correspondentes para o mesmo ID cue nas gravações ao redor. Uma mudança entre essas gravações permanece possível.

**Apenas as alterações salvas estão disponíveis.** Passe sobre o workspace UUID para verificar a origem e a hora. Na exportação final, o registrador lê projetos salvos compatíveis e backups offline. Ele verifica **Backups** e do projeto **… backups** pasta para os IDs workspace correspondentes. Ele usa a versão mais recente elegível no início ou antes do início da sessão e revisões elegíveis durante a sessão. Tempos de modificação do arquivo aproximados quando as alterações entraram em vigor. Edições não salvas e eventos playhead ausentes não podem ser recuperados. Duas gravações de uma mostra podem, portanto, exibir cue lists diferentes.

Use o runtime correspondente ao QLab 3.2.15, 4.7 ou 5 para captura ao vivo. Para reconstruir um relatório de uma gravação SQLite arquivada, forneça um projeto QLab 3, 4 ou 5 gravado explicitamente. Preservar o relatório original antes de reexportar.

```sh
python3 Engine/logger.py --export "/path/to/session.sqlite" --workspace-file "/path/to/show.qlab5"
```

## Investigar uma interrupção

Clique **Failures** para isolar entradas marcadas. Passe sobre o balcão para fila, inicialização e gravação de timings. Bandas vermelhas marcam intervalos de interrupção e não podem ser arrastadas. Replay dims e mostra um aviso listrado com um ponto de interrogação enquanto o estado gravado é incerto.

| Provas | O que verificar a seguir |
|---|---|
| gap ou offline | Localize a última resposta e a próxima conexão. Uma lacuna sozinha não pode estabelecer uma falha QLab. |
| transbordar | Verifique se há registros perdidos. Trate as contagens de eventos nesse intervalo como incompletas. |
| operação negada ou falhada | Leia os detalhes do evento e verifique a permissão ou operação aí nomeada. |
| media_skipped, media_timeout ou media_pending | Verifique se os metadados de destino estavam disponíveis. Confirme a reprodução separadamente usando eventos cue. |
| PANIC | Inspecione a ação e as paradas seguintes. O PANIC pode ser intencional. |

Para um teste reprodutível, registrar as versões QLab e macOS, resultado esperado, sintoma observado, tempo decorrido e marcador mais próximo. **All** e salve as linhas imediatamente antes e depois do incidente. Mantenha a gravação original para comparação.

Quando uma paragem tem um início correspondente, a Linha de Tempo detalhada mostra o intervalo decorrido e o número da linha inicial. Este intervalo inclui quaisquer pausas. Use os Controlos ou Tudo para inspecionar cues não- média. Uma paragem isolada não distingue um fim natural de uma interrupção manual.

## Histórico e exportações

Clique **QLab Show Logger** no breadcrumb para o histórico local agrupado por projeto. Clique no nome do projeto para as gravações do show. O histórico mostra uma contagem de falhas somente quando positivo. O link UUID pode abrir o projeto através do lançador instalado. **Abrir um workspace pode ativar automaticamente o cues.** Verifique o caminho antes de confirmar ou pressione Escape para cancelar.

Mantenha um item de histórico para começar a selecionar, então arraste entre os itens. O Shift- click seleciona um intervalo e o Command- click alterna os itens. Use o comando + A ou o controle de seleção para toda a lista. Escape limpa a seleção. A barra de ferramentas de exportação permanece disponível brevemente após a deseleção. Escolha **Combined** para uma saída ou **Individual** para sessões separadas.

Utilização **Export** Em uma sessão para escolher os dados que você precisa. Timing CSV resume splits. CSV completo preserva detalhes de eventos, incluindo estado armado e associações inferidas. Um campo armado em branco significa desconhecido. JSON mantém dados estruturados. QLab Media Log estima o uso de mídia da atividade gravada.

### Notas da sessão

Executar **Show Logger - Stop** fora do Show Mode. Uma vez que a gravação e exportação terminar, o lançador oferece **Save** ou **Skip**. Escape ignora a nota. O Show Mode sempre suprime este prompt. Para desativá-lo em outro lugar, defina `ASK_FOR_NOTES` para `false` no `~/Library/Application Support/QLab Show Logger/exports.json`. Esta configuração é por omissão true.

Use a bolha de fala em Replay, Timeline ou histórico para ler uma nota. **Edit in database** abre o editor nativo no Mac de gravação. Salve até 3.000 caracteres ou limpe o texto e salve para excluí-lo. Recarregue o HTML após salvar. As notas somente do navegador Previous aparecem como rascunhos em seu navegador original. Copie-os para o editor nativo para transferi-los.

A gravação interna do SQLite armazena a nota separadamente dos eventos. Salvando também atualiza a exportação de HTML e SQLite existente. Copie o HTML atualizado para leitura offline em outro computador. Cópias compartilhadas anteriormente não atualizam automaticamente. Reexportar do SQLite para produzir um novo relatório se um destino estiver offline.

**Privacy** — O HTML e o SQLite contêm a nota salva mesmo quando a opção PDF está desligada. Verifique seu conteúdo antes de compartilhar.

### Produção PDF

Abra **Export**, escolha todos os eventos, filtros atuais ou linhas selecionadas, em seguida, adicione notas de produção opcionais **Print / Save PDF** e escolher **Save as PDF** na janela de impressão. Desligue os cabeçalhos e rodapés do navegador para omitir o caminho local. As notas de produção só em PDF permanecem nesta página e são perdidas ao recarregar. As contas e marcadores seguem o escopo selecionado. Os comprimentos de saúde e interrupção do gravador descrevem toda a sessão.

O tempo de execução vive em `~/Library/Application Support/QLab Show Logger/`. Defina `EXPORT_SQLITE` ou `EXPORT_JSONL` como verdadeiro em `exports.json` antes de Reportar ou Stop para cópias adicionais. As gravações internas do SQLite permanecem sob `Sessions/<UUID>/Recordings` para recuperação, mesmo quando a exportação SQLite está desligada.

Reveja os arquivos antes de compartilhar. Os relatórios podem conter caminhos locais, identificadores, notas de operador e cues salvo que nunca foi executado. A repetição visual não requer a mídia original.


## 🔗 Presets de Recall

| Recall | Ação | Modo de execução | Configurações predefinidas |
| --- | --- | --- | --- |
| [Show Logger - Create Marks](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Show%20Logger%20-%20Create%20Marks.applescript) | Crie marcadores numerados ou pares cronometrados. | Apenas para Edit Mode | `LOG_ACTION="create_marks"`<br>`LOG_LABEL=""` |
| [Show Logger - Marker](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Show%20Logger%20-%20Marker.applescript) | Inserir um evento com nome. | Edit Mode ou Show Mode | `LOG_ACTION="marker"`<br>`LOG_LABEL="Marcador"` |
| [Show Logger - Report](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Show%20Logger%20-%20Report.applescript) | Antever ou exportar uma gravação. | Edit Mode ou Show Mode | `LOG_ACTION="report"`<br>`LOG_LABEL=""` |
| [Show Logger - Start](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Show%20Logger%20-%20Start.applescript) | Comecem a gravar. | Edit Mode ou Show Mode | `LOG_ACTION="start"`<br>`LOG_LABEL=""` |
| [Show Logger - Status](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Show%20Logger%20-%20Status.applescript) | Atualizar os Memos da sessão. | Edit Mode ou Show Mode | `LOG_ACTION="status"`<br>`LOG_LABEL=""` |
| [Show Logger - Stop](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Show%20Logger%20-%20Stop.applescript) | Finalize a sessão e escreva relatórios. | Edit Mode ou Show Mode | `LOG_ACTION="stop"`<br>`LOG_LABEL=""` |

## Solução de problemas

**O relatório não contém eventos cue.** Verifique o acesso de visualização UUID, OSC selecionado e o tempo de execução para a versão QLab ativa. Teste um GO conhecido antes de gravar um ensaio completo.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Show Logger](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V3/Tools/Show%20Logger.applescript) | QLab 3.2.15 | `Tools/Show Logger.scpt` |
| [Show Logger](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Show%20Logger.applescript) | QLab 4.7+ | `Tools/Show Logger.scpt` |
| [Show Logger](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Show%20Logger.applescript) | QLab 5 | `Tools/Show Logger.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Show Selection](/Qlab-Scripts/pt/docs/Show-Selection/) · [Show Mode](/Qlab-Scripts/pt/docs/Show-Mode/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
