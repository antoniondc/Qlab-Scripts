# QLab 5 · Mapa dos scripts
Inventário das duas sessões abertas antes da refatoração. Cada linha corresponde ao mesmo ID de cue nas duas sessões. Os atalhos vêm dos arquivos salvos. O estado armado e a ativação do atalho vêm das janelas abertas. Um traço indica que não há atalho ativo e armado.

Cada projeto contém 122 Script Cues, dos quais 53 têm atalho ativo e estão armados. Há 92 Recalls, 13 carregadores e 17 scripts locais. A diferença de configuração entre os dois Add Cue - Fade Out foi preservada.

## Atualização
- Utilities 1.9.3 centraliza os Recalls e a entrada direta dos scripts da biblioteca. Chamadas internas por runLinked herdam o contexto. Os scripts locais usam beginAction. Nudge endereça o OSC ao ID da sessão.
- Inventor de Inutilezas recebeu 30 alterações no editor, sem salvar. Default v5 estava fechado durante a aplicação. Para atualizar o template, abra o Default original em Edit sem cues ativos e execute **Aplicar no Default.command** neste Mac. Salve cada sessão depois de conferir as alterações. A ferramenta usa o backup local e ignora outros IDs. Não se aplica automaticamente a cópias com outro ID.
- Com várias sessões abertas, um evento de teclado recente pode reservar cada ação uma vez. O identificador do evento vem do macOS. O código não lê o texto digitado. O intervalo de dois segundos identifica atividade de teclado recente. Um clique mais recente desativa essa classificação. Um disparo OSC ou MIDI logo após uma tecla pode ser confundido com ela. O filtro não elimina disparos duplicados de rede. Sem foco no QLab e com várias sessões, a chamada é interrompida.
- A proteção não habilita comandos desarmados nem instala destinos ausentes. O importador antigo foi aposentado. Label files in use e Re-Target Files não estão instalados no pacote atual. Os geradores de logging foram protegidos na entrada. O texto que geram para novos cues continua independente.
- Validação funcional reservada ao operador. Nenhum cue foi disparado nesta atualização.

## Script Cues
| Nome | Inventor | Default | Fonte original | Destino ou ação | ID |
|---|---|---|---|---|---|
| (Y) Clear nested NUMBER | — | — | Local | Inline | 28F7CF23-A50D-4B2B-9C53-33B8BAB029E0 |
| (⌃V) Prepare fade PREVIEW | — | — | Local | Inline | C2F1DD29-B14A-449C-833E-C06964A1BB1A |
| Add Cue | — | — | Recall | Cue:Add Cue.scpt | 3C3E508A-5240-4748-BC8E-CE6BE0B759D0 |
| Add Cue - Arm | — | — | Recall | Cue:Add Cue.scpt | E902450C-C215-4412-9C88-09AC6D6BF396 |
| Add Cue - Audio | — | — | Recall | Cue:Add Cue.scpt | 52BEA61A-372E-476F-9244-EC2C8C9C95AF |
| Add Cue - Camera | — | — | Recall | Cue:Add Cue.scpt | CDD51B06-DE87-4385-A63C-CE8ED1CB36E4 |
| Add Cue - Devamp | 5 | 5 | Recall | Cue:Add Cue.scpt | 509493A3-C8C6-405E-BD8B-283AA260D460 |
| Add Cue - Disarm | — | — | Recall | Cue:Add Cue.scpt | D1D75E6D-2B32-4A57-98B2-2698940C5EA3 |
| Add Cue - Fade | — | — | Recall | Cue:Add Cue.scpt | 0357BBD0-6997-47B0-B608-2697CB3F398A |
| Add Cue - Fade In | — | — | Recall | Cue:Add Cue.scpt | E8EBB9BE-9F77-4E9E-8276-C8F24C1508AD |
| Add Cue - Fade In | ⇧& | ⇧& | Recall | Cue:Add Cue.scpt | 9276F208-9BB1-4689-81D2-5B88CEB11CD0 |
| Add Cue - Fade Out | 7 | 7 | Recall | Cue:Add Cue.scpt | 9037EA1B-3C77-4913-B0A2-4AB4852EEC11 |
| Add Cue - GoTo | — | — | Recall | Cue:Add Cue.scpt | F2A2FC84-8BA9-4CEB-8B09-E90D60FD7558 |
| Add Cue - Group | 0 | 0 | Recall | Cue:Add Cue.scpt | 99B1DFC8-EF46-4FCF-8114-90AC41A95FCE |
| Add Cue - Light | — | — | Recall | Cue:Add Cue.scpt | 4F461307-C890-497A-BD01-1485C5C549A6 |
| Add Cue - Load | 4 | 4 | Recall | Cue:Add Cue.scpt | 21654035-CADF-4D38-A613-1ABFA48BBC13 |
| Add Cue - Memo | — | — | Recall | Cue:Add Cue.scpt | 9B87C985-9A8D-4534-822C-BEAB8AAB0858 |
| Add Cue - Mic | — | — | Recall | Cue:Add Cue.scpt | 6B502B95-3428-40E5-8D50-8DA36133128D |
| Add Cue - MIDI | — | — | Recall | Cue:Add Cue.scpt | 6D91456D-D733-4CDB-A60A-96F97EDDB062 |
| Add Cue - MIDI File | — | — | Recall | Cue:Add Cue.scpt | 551FBBFE-6666-4202-B801-0741C2B230B4 |
| Add Cue - Network | — | — | Recall | Cue:Add Cue.scpt | BF6C1A09-2CF4-41C1-80EA-C05654D5AA74 |
| Add Cue - Pause | 3 | 3 | Recall | Cue:Add Cue.scpt | 730CE7CC-FCDB-4D4B-883F-5C03B11C7B89 |
| Add Cue - Reset | — | — | Recall | Cue:Add Cue.scpt | B203C6EF-DE9F-48A0-905A-E557DDEFF8AD |
| Add Cue - Start | 1 | 1 | Recall | Cue:Add Cue.scpt | 99653445-76C5-4914-B34C-F1318A18E9DD |
| Add Cue - Stop | 2 | 2 | Recall | Cue:Add Cue.scpt | 3F954F63-9EDF-4B50-9863-31492AFF9F98 |
| Add Cue - Target | 6 | 6 | Recall | Cue:Add Cue.scpt | E327C95D-B3F1-4333-BF31-8C9AB73F92BD |
| Add Cue - Text | — | — | Recall | Cue:Add Cue.scpt | B9C48286-ECA5-4819-B6DB-FD2A65E12D51 |
| Add Cue - Timecode | — | — | Recall | Cue:Add Cue.scpt | B8627F1B-1B9F-4EA5-B5BA-D19A96B29BFC |
| Add Cue - Video | — | — | Recall | Cue:Add Cue.scpt | 72BE41DC-D205-4300-BD7B-305A251B8BF7 |
| Add Cue - Wait | 8 | 8 | Recall | Cue:Add Cue.scpt | D5C83AF0-15A7-40F4-B5E3-151EAF5476F9 |
| Add Section Heading | 9 | 9 | Recall | Tools:Add Section Heading.scpt | 6FFA8514-E732-4D8A-A5FE-07C4361DA773 |
| Apply Cue Template | ⇧⌥T | ⇧⌥T | Recall | Cue:Inspector:Audio Level:Apply Cue Template.scpt | CD23925D-BF34-4670-9452-1373917090FF |
| Audio convertion | ⇧⌥C | ⇧⌥C | Recall | Cue:Inspector:Audio Level:Audio Convert.scpt | 3B288640-CBE7-4392-A64D-78A34C5EEE33 |
| AutoSave | — | — | Recall | Files:AutoSave.scpt | FC3336FD-F4B9-4DC1-8267-751BEDF98337 |
| Bundle & organize | — | — | Recall | Files:Bundle & organize.scpt | 90639D44-2F6C-4390-A5CB-F1069D7F3F06 |
| Clean or Reset Cue Name | — | — | Recall | Tools:Clean or Reset Cue Name.scpt | C7A88EF2-84E6-4D27-8763-6A7D1F7500AA |
| CLEAR LOGGING NOTES | — | — | Local | Inline | 44944CF6-AC76-4F24-A3CB-16C23D43429D |
| CRASH fade | — | — | Local | Inline | 13B16F56-B8D6-48C4-8001-0AA5B0199576 |
| Create Line Check Cues | ⇧⌃⌥K | ⇧⌃⌥K | Recall | Tools:Create Line Check Cues.scpt | F08D4D8D-644A-4C68-883F-2FD2044A775C |
| Create Logging Cues Existing Show | — | — | Local | Inline | 51B0F76B-140C-4312-B876-3B8C17F7E632 |
| Create Logging Start/Stop while building showfile | — | — | Local | Inline | 91DE6BE9-C5D3-4060-B1C3-22572D63E013 |
| Cue Adjust Selection | — | — | Recall | Cue:Inspector:Cue Adjust Selection.scpt | 75B7BDA4-11F0-4772-819C-FDFE6F59269B |
| FORCE fade | — | — | Local | Inline | EF4DCCB9-5C2F-4593-9EEE-03001C74DF84 |
| FORCE running fades | — | — | Local | Inline | 0C6756D2-2540-4EC7-9593-7F1E94B7C588 |
| Import and export csv | — | — | Recall | Files:Import and export csv.scpt | 77303D33-5641-46EE-8971-2EE1AB4E394B |
| Import scripts as cues or linked | — | — | Recall | **Ausente** Import scripts as cues or linked.scpt | A0D104D8-6E0C-498F-8D5C-15B752F79FE2 |
| Jump to End | ⌥0 | ⌥0 | Recall | View:Jump to End.scpt | 99F2E972-3A9F-4085-AA66-5D6BF2D7939B |
| Label files in use | — | — | Carregador | **Ausente** Files:Label files in use.scpt | E61EECE6-56E7-47B2-9F40-013923AA5B02 |
| Level normalization | ⇧⌥L | ⇧⌥L | Recall | Cue:Inspector:Audio Level:Level Normalize:Level Normalize.scpt | A5BFFF3D-7DAB-406E-9F5D-0C3BE597A1EB |
| Loop Cue | — | — | Recall | SFX Variations:Loop Cue.scpt | BA8A41A9-41D4-4914-98D7-388DD3E5B296 |
| Make Pre/Post Logging | — | — | Local | Inline | 06DDD0A1-A613-43DF-A6BE-EB1E0BA6C169 |
| Move to Cut List | x | x | Recall | Tools:Move to Cut List.scpt | DD1F7D01-2691-4131-82DD-20066A6DD3EB |
| Music Fadein | — | — | Carregador | Control:Applications:Media player control.scpt | 9289FF65-B7B2-4931-A760-5C7F30072899 |
| Music Fadeout | — | — | Carregador | Control:Applications:Media player control.scpt | 90B79B98-790D-4C59-AE2C-7C8B28B10A0B |
| Music Play/Pause | — | — | Carregador | Control:Applications:Media player control.scpt | CECF2C18-DD98-4FC0-A718-1C1886FDEACE |
| Navigate | — | — | Recall | View:Navigate Cues.scpt | 0B92D926-4193-4D4E-944B-FC8653D58584 |
| Navigate Audio Cue | ⌥1 | ⌥1 | Recall | View:Navigate Cues.scpt | 98CB8EBC-C55F-4599-A5C8-A3BC2174C267 |
| Navigate Broken Cue | ⌥7 | ⌥7 | Recall | View:Navigate Cues.scpt | FF30D860-E077-42D1-889B-77B658CB0E2E |
| Navigate Color Cue | ⌥6 | ⌥6 | Recall | View:Navigate Cues.scpt | 649BC2F4-91FC-41C6-A64B-B4A215759DEE |
| Navigate Loaded Cue | ⌥4 | ⌥4 | Recall | View:Navigate Cues.scpt | 58F6AEEA-C02F-4FBA-B692-E9B5E330550C |
| Navigate Output Cue | ⌥5 | ⌥5 | Recall | View:Navigate Cues.scpt | 5EF0DC11-ECB8-49F0-825F-A267797408CA |
| Navigate Paused Cue | ⌥2 | ⌥2 | Recall | View:Navigate Cues.scpt | 4B465507-41D9-4D37-A96F-D2E488EAA7FC |
| Navigate Running Cue | ⌥8 | ⌥8 | Recall | View:Navigate Cues.scpt | 7932A18E-6A3F-4EB2-A14C-4FBDE819D3D9 |
| Navigate Video Cue | ⌥3 | ⌥3 | Recall | View:Navigate Cues.scpt | 7CE31CC8-9BEC-418B-AE83-9DED2D8A4E90 |
| Nudge +10s | ⌃⌥. | ⌃⌥. | Local | Inline | 49946B4D-EC7F-4659-9D37-A96FC0122036 |
| Nudge +5s | ⌥. | ⌥. | Local | Inline | 1CAF2937-2918-4359-8CA5-2C7150F6F611 |
| Nudge -10s | ⌃⌥, | ⌃⌥, | Local | Inline | E619802B-6909-44C8-9FFB-DB1CB9632692 |
| Nudge -5s | ⌥, | ⌥, | Local | Inline | B438EB2D-596C-4273-8921-63604D825597 |
| Overrides Enable | ⇧⌃⌥O | ⇧⌃⌥O | Local | Inline | 0D5D21B1-47B7-4129-A4B9-FAB734F6179F |
| PreWait batch | — | — | Local | Inline | 98720CEB-C096-44D1-BD54-DE0D9C1ED0BE |
| QLab Time & Loops Multi Toggle | — | — | Recall | Cue:Inspector:Time & Loops:QLab Time & Loops Multi Toggle.scpt | ECB5C5A6-FD1E-4FBC-9CAC-CDF6AA075DF6 |
| Random Repeat Cue | — | — | Recall | SFX Variations:Random Repeat Cue.scpt | 9A5A6830-4204-49AA-BC67-01692DC724BC |
| Re-Target Files | — | — | Recall | **Ausente** Cue:Inspector:Basics:Re-Target Files.scpt | 904391C2-FF51-4706-B447-2D57AE4182EE |
| Record_logic | — | — | Recall | Control:Applications:Logic Pro:Record_logic.scpt | C1C2D896-CBC6-49D0-B19E-9D372FC684ED |
| Renumber select cues | ⌥r | ⌥r | Recall | Tools:Renumber select cues.scpt | B3E2B4A0-4582-44E9-86DB-96BFA9606D0F |
| Reveal target audio file in finder | ⇧⌥R | ⇧⌥R | Recall | Cue:Inspector:Basics:Reveal target audio file in finder.scpt | CFAFD53E-A740-4EB8-8CE2-32D5BFF3530D |
| Route cues to template | — | — | Recall | Cue:Inspector:Audio Level:Route cues to template.scpt | 0EF38A56-769E-4450-BE53-969A5D1247E1 |
| Sanitize Q Name | — | — | Recall | Tools:Sanitize Q Name.scpt | B339D2AC-1E98-4B1C-A5D6-61A225207465 |
| Save New Version | — | — | Recall | Files:Save New Version.scpt | BF05EFAC-CCA0-40FB-8D6B-1F07B9375384 |
| Set color | ⌥c | ⌥c | Recall | Cue:Inspector:Basics:Set Color.scpt | CB8648CF-DE07-4DEE-A810-CB5190DDAFE5 |
| SET COLOR BY TYPE | — | — | Recall | Tools:SET COLOR BY TYPE.scpt | 09CE7231-9EDF-4496-A986-71EFD9233E4B |
| SET DURATION, BATCH | — | — | Local | Inline | DE696BCF-2355-401C-B52B-ADEAA4E3D2BC |
| Set level +0 Absolute | ⌃⌥\ | ⌃⌥\ | Recall | Cue:Inspector:Audio Level:Set Level.scpt | B0BF8193-7036-4B9A-BB7A-F886F78B31A6 |
| Set level +1 | — | — | Recall | Cue:Inspector:Audio Level:Set Level.scpt | 39DA2C05-FEA1-4360-AAB7-B7E0747F38E9 |
| Set level +10 | ⌃⌥] | ⌃⌥] | Recall | Cue:Inspector:Audio Level:Set Level.scpt | E9B59543-EE09-41F7-89E1-118F43848CC4 |
| Set level +2.5 | ⌥] | ⌥] | Recall | Cue:Inspector:Audio Level:Set Level.scpt | C8B55A2A-721C-4444-A042-12464710BC21 |
| Set level -1 | — | — | Recall | Cue:Inspector:Audio Level:Set Level.scpt | 729FDED1-C8A0-45F8-B45B-E7E8E0D75CB8 |
| Set level -10 | ⌃⌥[ | ⌃⌥[ | Recall | Cue:Inspector:Audio Level:Set Level.scpt | FFA1354C-CC66-4DB1-9C19-9DBF0EEFEE2D |
| Set level -120 | — | — | Recall | Cue:Inspector:Audio Level:Set Level.scpt | DC967C44-DB84-4583-81AF-1382CF16B04B |
| Set level -2.5 | ⌥[ | ⌥[ | Recall | Cue:Inspector:Audio Level:Set Level.scpt | 46D5F471-BEAE-46C3-A79E-6623C503FADE |
| Set level delta | ⌃\ | ⌃\ | Recall | Cue:Inspector:Audio Level:Set Level.scpt | 87DEF6A7-DE9F-4D3E-9A82-619215407FB7 |
| SET POST WAIT, BATCH | — | — | Local | Inline | 0DFFAC4A-6DD6-4F25-BAD1-D30FA61A803D |
| Show Mode | — | — | Recall | View:Show Mode.scpt | A05D01AD-5594-4F74-B8ED-789F418AA92A |
| Show Selection | — | — | Recall | Tools:Show Selection.scpt | EBE4B67B-8950-40D3-9E0F-4AEA4906F654 |
| Shuffles child cues inside a Group | — | — | Recall | SFX Variations:Shuffles child cues inside a Group.scpt | 862FA063-6706-48F3-88B5-12E42521A8A1 |
| Skip Disarmed Cues | Space | Space | Recall | Cue:Inspector:Basics:Skip Disarmed Cues.scpt | 78080A39-D77E-4174-B8B5-5D2898A4280D |
| SPLIT selected Audio Cue at waveform cursor | ⇧⌥W | ⇧⌥W | Recall | Cue:Inspector:Time & Loops:SPLIT selected Audio Cue at waveform cursor.scpt | A72D89EB-3F16-45F1-AF2E-BB3C7D6EDFB0 |
| Spotify Fadein | — | — | Carregador | Control:Applications:Media player control.scpt | D329A3DC-7085-4238-9EA4-6E5FD0B8590E |
| Spotify Fadeout | — | — | Carregador | Control:Applications:Media player control.scpt | 17FCD387-EEA7-4581-A2E6-7DD5D37ADB06 |
| Spotify Play/Pause | — | — | Carregador | Control:Applications:Media player control.scpt | B9999DC4-CD54-471E-BA79-8B222E59FA04 |
| Switch List Cue | — | — | Recall | View:Switch List Cue.scpt | 7023613B-AEAD-4D4C-9768-0EC6A46C129B |
| Switch List Cue 1 | F1 | F1 | Recall | View:Switch List Cue.scpt | 277147CB-670B-4D1C-BEB2-16E9EEB0E2BF |
| Switch List Cue 2 | F2 | F2 | Recall | View:Switch List Cue.scpt | C8276F60-011B-46CD-9CF0-F6D51D3E5480 |
| Switch List Cue 3 | F3 | F3 | Recall | View:Switch List Cue.scpt | 626F86E9-DF52-4B2D-8E85-DDC629578B19 |
| Switch List Cue 4 | F4 | F4 | Recall | View:Switch List Cue.scpt | 53873FD6-AEB4-44B2-8C29-8F449EA2AB6E |
| Switch List Cue 5 | F5 | F5 | Recall | View:Switch List Cue.scpt | C9494F1D-1484-4678-B8D9-C4B703EDCE80 |
| Switch List Cue 6 | F6 | F6 | Recall | View:Switch List Cue.scpt | 146E33E2-A7F3-423E-8AAE-0D8EEE993B81 |
| Switch List Cue 7 | F7 | F7 | Recall | View:Switch List Cue.scpt | A7AC8105-251C-4723-8137-F3D8230400A0 |
| Switch List Cue 8 | F8 | F8 | Recall | View:Switch List Cue.scpt | 76638AA9-0393-4D15-AE14-6D30F1EA16E8 |
| Tidal Fadein | — | — | Carregador | Control:Applications:Media player control.scpt | CD482585-CDEE-42A7-9806-4C5FC9048535 |
| Tidal Fadeout | — | — | Carregador | Control:Applications:Media player control.scpt | 8D1C81D0-BE7A-4EA9-B12C-4461A62C9DA0 |
| Tidal Play/Pause | — | — | Carregador | Control:Applications:Media player control.scpt | 3B2E90FD-CC10-4983-A825-A36EDCDF6D0C |
| Toggle Arm | a | a | Recall | Cue:Inspector:Basics:QLab Multi Toggle.scpt | 20A411E7-44F6-47E1-973F-89EE46E67AC1 |
| Toggle Autoload | l | l | Recall | Cue:Inspector:Basics:QLab Multi Toggle.scpt | 7C8B6985-831A-42A0-818C-22DCE18F77F4 |
| Toggle Flag | — | — | Recall | Cue:Inspector:Basics:QLab Multi Toggle.scpt | 3CCD61E7-3176-4047-87B1-3143E7156B54 |
| Trim Audio Silence | ⌃⌥t | ⌃⌥t | Recall | Cue:Inspector:Time & Loops:Trim Audio Silence.scpt | 27114413-B285-4BE3-B44C-1A85F0C45C08 |
| Undo Go | ⇧Space | ⇧Space | Recall | View:Undo Go.scpt | 7219570C-1397-46D4-90E1-38D28657F2C9 |
| Undo Go Normal | — | — | Recall | View:Undo Go(normal).scpt | 57D2F42F-418D-4CBB-A575-6445B0904C22 |
| Universal QLab Media Controller | — | — | Recall | Control:Applications:Media player control.scpt | E12DF6B2-9527-4AC0-8833-C1AFDEB9BAE0 |
| VLC Fadein | — | — | Carregador | Control:Applications:Media player control.scpt | 900AD646-9AB4-4CAD-845C-68899D8FD10F |
| VLC Fadeout | — | — | Carregador | Control:Applications:Media player control.scpt | FAA68230-FB2E-4644-B963-E26A0EB7DBFF |
| VLC Play/Pause | — | — | Carregador | Control:Applications:Media player control.scpt | 306637CE-7B42-4792-9A71-F333AFEAE5B6 |

## Arquivos Recall da suíte

| Arquivo | Destino |
|---|---|
| Add Cue - Arm.applescript | Cue:Add Cue.scpt |
| Add Cue - Audio.applescript | Cue:Add Cue.scpt |
| Add Cue - Camera.applescript | Cue:Add Cue.scpt |
| Add Cue - Devamp.applescript | Cue:Add Cue.scpt |
| Add Cue - Disarm.applescript | Cue:Add Cue.scpt |
| Add Cue - Fade In.applescript | Cue:Add Cue.scpt |
| Add Cue - Fade Out.applescript | Cue:Add Cue.scpt |
| Add Cue - Fade.applescript | Cue:Add Cue.scpt |
| Add Cue - GoTo.applescript | Cue:Add Cue.scpt |
| Add Cue - Group.applescript | Cue:Add Cue.scpt |
| Add Cue - Light.applescript | Cue:Add Cue.scpt |
| Add Cue - Load.applescript | Cue:Add Cue.scpt |
| Add Cue - MIDI File.applescript | Cue:Add Cue.scpt |
| Add Cue - MIDI.applescript | Cue:Add Cue.scpt |
| Add Cue - Memo.applescript | Cue:Add Cue.scpt |
| Add Cue - Mic.applescript | Cue:Add Cue.scpt |
| Add Cue - Network.applescript | Cue:Add Cue.scpt |
| Add Cue - Pause.applescript | Cue:Add Cue.scpt |
| Add Cue - Reset.applescript | Cue:Add Cue.scpt |
| Add Cue - Start.applescript | Cue:Add Cue.scpt |
| Add Cue - Stop.applescript | Cue:Add Cue.scpt |
| Add Cue - Target.applescript | Cue:Add Cue.scpt |
| Add Cue - Text.applescript | Cue:Add Cue.scpt |
| Add Cue - Timecode.applescript | Cue:Add Cue.scpt |
| Add Cue - Video.applescript | Cue:Add Cue.scpt |
| Add Cue - Wait.applescript | Cue:Add Cue.scpt |
| Add Section Heading.applescript | Tools:Add Section Heading.scpt |
| Apply Cue Template.applescript | Cue:Inspector:Audio Level:Apply Cue Template.scpt |
| Audio convertion.applescript | Cue:Inspector:Audio Level:Audio Convert.scpt |
| AutoSave.applescript | Files:AutoSave.scpt |
| Bundle & organize.applescript | Files:Bundle & organize.scpt |
| Clean or Reset Cue Name.applescript | Tools:Clean or Reset Cue Name.scpt |
| Create Line Check Cues.applescript | Tools:Create Line Check Cues.scpt |
| Cue Adjust Selection.applescript | Cue:Inspector:Cue Adjust Selection.scpt |
| Import and export csv.applescript | Files:Import and export csv.scpt |
| Jump to End.applescript | View:Jump to End.scpt |
| Level normalization.applescript | Cue:Inspector:Audio Level:Level Normalize:Level Normalize.scpt |
| Loop Cue.applescript | SFX Variations:Loop Cue.scpt |
| Move to Cut List.applescript | Tools:Move to Cut List.scpt |
| Navigate Audio Cue.applescript | View:Navigate Cues.scpt |
| Navigate Broken Cue.applescript | View:Navigate Cues.scpt |
| Navigate Color Cue.applescript | View:Navigate Cues.scpt |
| Navigate Loaded Cue.applescript | View:Navigate Cues.scpt |
| Navigate Output Cue.applescript | View:Navigate Cues.scpt |
| Navigate Paused Cue.applescript | View:Navigate Cues.scpt |
| Navigate Running Cue.applescript | View:Navigate Cues.scpt |
| Navigate Video Cue.applescript | View:Navigate Cues.scpt |
| Navigate.applescript | View:Navigate Cues.scpt |
| QLab Time & Loops Multi Toggle.applescript | Cue:Inspector:Time & Loops:QLab Time & Loops Multi Toggle.scpt |
| Random Repeat Cue.applescript | SFX Variations:Random Repeat Cue.scpt |
| Re-Target Files.applescript | Cue:Inspector:Basics:Re-Target Files.scpt |
| Record_logic.applescript | Control:Applications:Logic Pro:Record_logic.scpt |
| Renumber Select Cues.applescript | Tools:Renumber select cues.scpt |
| Reveal target audio file in finder.applescript | Cue:Inspector:Basics:Reveal target audio file in finder.scpt |
| Route cues to template.applescript | Cue:Inspector:Audio Level:Route cues to template.scpt |
| SET COLOR BY TYPE.applescript | Tools:SET COLOR BY TYPE.scpt |
| SPLIT selected Audio Cue at waveform cursor.applescript | Cue:Inspector:Time & Loops:SPLIT selected Audio Cue at waveform cursor.scpt |
| Sanitize Q Name.applescript | Tools:Sanitize Q Name.scpt |
| Save New Version.applescript | Files:Save New Version.scpt |
| Set color.applescript | Cue:Inspector:Basics:Set Color.scpt |
| Set level +0 Absolute.applescript | Cue:Inspector:Audio Level:Set Level.scpt |
| Set level +1.applescript | Cue:Inspector:Audio Level:Set Level.scpt |
| Set level +10.applescript | Cue:Inspector:Audio Level:Set Level.scpt |
| Set level +2.5.applescript | Cue:Inspector:Audio Level:Set Level.scpt |
| Set level -1.applescript | Cue:Inspector:Audio Level:Set Level.scpt |
| Set level -10.applescript | Cue:Inspector:Audio Level:Set Level.scpt |
| Set level -120.applescript | Cue:Inspector:Audio Level:Set Level.scpt |
| Set level -2.5.applescript | Cue:Inspector:Audio Level:Set Level.scpt |
| Set level delta.applescript | Cue:Inspector:Audio Level:Set Level.scpt |
| Show Mode.applescript | View:Show Mode.scpt |
| Show Selection.applescript | Tools:Show Selection.scpt |
| Shuffles child cues inside a Group.applescript | SFX Variations:Shuffles child cues inside a Group.scpt |
| Skip Disarmed Cues.applescript | Cue:Inspector:Basics:Skip Disarmed Cues.scpt |
| Switch List Cue 1.applescript | View:Switch List Cue.scpt |
| Switch List Cue 2.applescript | View:Switch List Cue.scpt |
| Switch List Cue 3.applescript | View:Switch List Cue.scpt |
| Switch List Cue 4.applescript | View:Switch List Cue.scpt |
| Switch List Cue 5.applescript | View:Switch List Cue.scpt |
| Switch List Cue 6.applescript | View:Switch List Cue.scpt |
| Switch List Cue 7.applescript | View:Switch List Cue.scpt |
| Switch List Cue.applescript | View:Switch List Cue.scpt |
| Toggle Arm.applescript | Cue:Inspector:Basics:QLab Multi Toggle.scpt |
| Toggle Autoload.applescript | Cue:Inspector:Basics:QLab Multi Toggle.scpt |
| Toggle Flag.applescript | Cue:Inspector:Basics:QLab Multi Toggle.scpt |
| Trim Audio Silence.applescript | Cue:Inspector:Time & Loops:Trim Audio Silence.scpt |
| Undo Go Normal.applescript | View:Undo Go(normal).scpt |
| Undo Go.applescript | View:Undo Go.scpt |
| Universal QLab Media Controller.applescript | Control:Applications:Media player control.scpt |

## Implementações da biblioteca

| Versão | Caminho | Entrada |
|---|---|
| V4 | Control/Applications/Logic Pro/Record_logic.applescript | beginExecution(4, false, false) |
| V4 | Control/Applications/Media player control.applescript | beginExecution(4, false, false) |
| V4 | Cue/Add Cue.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Audio Level/Audio Convert.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Audio Level/Level Normalize/Level Normalize.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Audio Level/Route cues to template.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Audio Level/Set Level.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Basics/QLab Multi Toggle.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Basics/Re-Target Files.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Basics/Reveal target audio file in finder.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Basics/Set Color.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Basics/Skip Disarmed Cues.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Cue Adjust Selection.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Time & Loops/QLab Time & Loops Multi Toggle.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Time & Loops/SPLIT selected Audio Cue at waveform cursor.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Time & Loops/Trim Audio Silence.applescript | beginExecution(4, true, false) |
| V4 | Cue/Inspector/Time & Loops/U- load nest of cues to waveform CURSOR.applescript | beginExecution(4, true, false) |
| V4 | Files/AutoSave.applescript | beginExecution(4, true, false) |
| V4 | Files/AutoSave_Close.applescript | beginExecution(4, false, false) |
| V4 | Files/AutoSave_Open.applescript | beginExecution(4, false, false) |
| V4 | Files/Bundle & organize.applescript | beginExecution(4, true, false) |
| V4 | Files/Import and export csv.applescript | beginExecution(4, true, false) |
| V4 | Files/Label files in use.applescript | beginExecution(4, true, false) |
| V4 | Files/Save New Version.applescript | beginExecution(4, true, false) |
| V4 | SFX Variations/Loop Cue.applescript | beginExecution(4, true, false) |
| V4 | SFX Variations/Random Repeat Cue.applescript | beginExecution(4, true, false) |
| V4 | SFX Variations/Shuffles child cues inside a Group.applescript | beginExecution(4, true, false) |
| V4 | Tools/Add Section Heading.applescript | beginExecution(4, true, false) |
| V4 | Tools/Clean or Reset Cue Name.applescript | beginExecution(4, true, false) |
| V4 | Tools/Create Line Check Cues.applescript | beginExecution(4, true, false) |
| V4 | Tools/Move to Cut List.applescript | beginExecution(4, true, false) |
| V4 | Tools/Renumber select cues.applescript | beginExecution(4, true, false) |
| V4 | Tools/SET COLOR BY TYPE.applescript | beginExecution(4, true, false) |
| V4 | Tools/Sanitize Q Name.applescript | beginExecution(4, true, false) |
| V4 | Tools/Show Selection.applescript | beginExecution(4, true, false) |
| V4 | Tools/Speaker Polarity Check.applescript | beginExecution(4, true, false) |
| V4 | View/Jump to End.applescript | beginExecution(4, true, false) |
| V4 | View/Navigate Cues.applescript | beginExecution(4, true, false) |
| V4 | View/Switch List Cue.applescript | beginExecution(4, true, false) |
| V4 | View/Undo Go(normal).applescript | beginExecution(4, true, false) |
| V4 | View/Undo Go.applescript | beginExecution(4, true, false) |
| V5 | Control/Applications/Logic Pro/Record_logic.applescript | beginExecution(5, false, false) |
| V5 | Control/Applications/Media player control.applescript | beginExecution(5, false, false) |
| V5 | Cue/Add Cue.applescript | beginExecution(5, true, false) |
| V5 | Cue/Inspector/Audio Level/Apply Cue Template.applescript | beginExecution(5, true, false) |
| V5 | Cue/Inspector/Audio Level/Audio Convert.applescript | beginExecution(5, true, false) |
| V5 | Cue/Inspector/Audio Level/Level Normalize/Level Normalize.applescript | beginExecution(5, true, false) |
| V5 | Cue/Inspector/Audio Level/Route cues to template.applescript | beginExecution(5, true, false) |
| V5 | Cue/Inspector/Audio Level/Set Level.applescript | beginExecution(5, true, false) |
| V5 | Cue/Inspector/Basics/QLab Multi Toggle.applescript | beginExecution(5, true, false) |
| V5 | Cue/Inspector/Basics/Reveal target audio file in finder.applescript | beginExecution(5, true, false) |
| V5 | Cue/Inspector/Basics/Set Color.applescript | beginExecution(5, true, false) |
| V5 | Cue/Inspector/Basics/Skip Disarmed Cues.applescript | beginExecution(5, true, false) |
| V5 | Cue/Inspector/Cue Adjust Selection.applescript | beginExecution(5, true, false) |
| V5 | Cue/Inspector/Time & Loops/QLab Time & Loops Multi Toggle.applescript | beginExecution(5, true, false) |
| V5 | Cue/Inspector/Time & Loops/SPLIT selected Audio Cue at waveform cursor.applescript | beginExecution(5, true, false) |
| V5 | Cue/Inspector/Time & Loops/Trim Audio Silence.applescript | beginExecution(5, true, false) |
| V5 | Files/AutoSave.applescript | beginExecution(5, true, false) |
| V5 | Files/Bundle & organize.applescript | beginExecution(5, true, false) |
| V5 | Files/Import and export csv.applescript | beginExecution(5, true, false) |
| V5 | Files/Save New Version.applescript | beginExecution(5, true, false) |
| V5 | SFX Variations/Loop Cue.applescript | beginExecution(5, true, false) |
| V5 | SFX Variations/Random Repeat Cue.applescript | beginExecution(5, true, false) |
| V5 | SFX Variations/Shuffles child cues inside a Group.applescript | beginExecution(5, true, false) |
| V5 | Tools/Add Section Heading.applescript | beginExecution(5, true, false) |
| V5 | Tools/Clean or Reset Cue Name.applescript | beginExecution(5, true, false) |
| V5 | Tools/Create Line Check Cues.applescript | beginExecution(5, true, false) |
| V5 | Tools/Move to Cut List.applescript | beginExecution(5, true, false) |
| V5 | Tools/Renumber select cues.applescript | beginExecution(5, true, false) |
| V5 | Tools/SET COLOR BY TYPE.applescript | beginExecution(5, true, false) |
| V5 | Tools/Sanitize Q Name.applescript | beginExecution(5, true, false) |
| V5 | Tools/Show Selection.applescript | beginExecution(5, true, false) |
| V5 | View/Jump to End.applescript | beginExecution(5, true, false) |
| V5 | View/Navigate Cues.applescript | beginExecution(5, true, false) |
| V5 | View/Show Mode.applescript | beginExecution(5, true, true) |
| V5 | View/Switch List Cue.applescript | beginExecution(5, true, false) |
| V5 | View/Undo Go(normal).applescript | beginExecution(5, true, false) |
| V5 | View/Undo Go.applescript | beginExecution(5, true, false) |
