[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Controle](/Qlab-Scripts/pt/docs/Scripts/#controle)

# 🎛️ Media player control

Controle um player externo de um QLab Script Cue.

## 🚀 Início rápido

**Seleção** — Não é preciso selecionar cues. Abra o player desejado e confira o dispositivo de saída.

> [!WARNING]
> As faixas de volume e as ações disponíveis variam conforme o player. Confira o dispositivo de saída antes de reproduzir.

1. Altere a ação Alternada fornecida para Pause como mostrado abaixo.
2. Start uma pista de teste em um nível seguro.
3. Execute **Universal QLab Media Controller**.

**Resultado esperado**

O player selecionado pausa. Um segundo Pause deve deixá-lo em pausa.

## Como funciona

O Recall passa o player e a ação para um manipulador específico do player. A opção depende do estado de transporte atual. Os nomes dos menus, os intervalos de volume e as ações disponíveis variam de acordo com o player.

## 🧪 Exemplos e configuração

### Usar um comando de pausa previsível

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Universal QLab Media Controller**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set USER_APP to "Spotify"
set ACTION_TO_PERFORM to "pause"
```

Tente o comando tanto durante a reprodução como durante a pausa. Use o `"Toggle"` apenas quando o mesmo controle deve alternar entre a reprodução e a pausa. Para as ações da lista de reprodução, verifique `SPOTIFY_ARG` ou `PLAYLIST_NAME`. Outras opções específicas do player incluem `SHUFFLE_PLAYLIST`, `REPEAT_PLAYLIST`, `SET_VOLUME` e `ENABLE_EQ`. Para as legendas do menu TIDAL, verifique `SCRIPT_LANG`. O preset fornecido também define `USER_MODE` para `"complete"` e `FADE_TIME` para 30.

## 🔗 Recall

**Modo de execução** — Conforme a configuração do workspace.

Fonte do Recall · [Universal QLab Media Controller](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Universal%20QLab%20Media%20Controller.applescript)

Configurações predefinidas

- `USER_APP` = `"Spotify"`
- `USER_MODE` = `"complete"`
- `ACTION_TO_PERFORM` = `"Toggle"`
- `FADE_TIME` = `30`

## Solução de problemas

**O player não responde.** Verifique o nome do aplicativo, as permissões de ação e automação suportadas. Os controles direcionados por menu também podem precisar de acesso à acessibilidade.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Media player control](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Control/Applications/Media%20player%20control.applescript) | QLab 4 | `Control/Applications/Media player control.scpt` |
| [Media player control](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Control/Applications/Media%20player%20control.applescript) | QLab 5 | `Control/Applications/Media player control.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Record logic](/Qlab-Scripts/pt/docs/Record-logic/) · [Show Mode](/Qlab-Scripts/pt/docs/Show-Mode/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
