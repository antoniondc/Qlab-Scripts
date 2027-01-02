[Início](/Qlab-Scripts/pt/docs/Home/) › [Todos os guias](/Qlab-Scripts/pt/)

# 🚀 Início rápido

Crie um Fade Out de seis segundos sem iniciar a reprodução.

Você precisa da [biblioteca instalada](/Qlab-Scripts/pt/docs/Installation/) e de um [atalho de teclado](/Qlab-Scripts/pt/docs/Templates/#atalhos-de-teclado-e-gatilhos) para **Add Cue - Fade Out**. Se ainda não tiver esse Recall, [importe-o primeiro](/Qlab-Scripts/pt/docs/Installation/#recalls-incorporados-no-qlab).

## 1. Selecione uma cue de áudio

Em um workspace de ensaio, mude para **Edit Mode** e selecione uma cue de áudio com um arquivo vinculado. Vamos chamá-la de **DEMO**, mas você pode manter o nome original.

![DEMO selected in Time & Loops with the Recall above it](/Qlab-Scripts/wiki/Imagens/DEMO/01-demo.png)

## 2. Acione o Recall

Com **DEMO** selecionada, pressione o atalho de **Add Cue - Fade Out** e aceite a duração de **6 segundos**.

O QLab cria uma cue Fade. A reprodução do áudio continua parada.

## 3. Verifique o resultado

Selecione o Fade criado. Antes de iniciar a reprodução, confira no Inspector se o alvo é **DEMO**.

| Configuração | O que verificar |
|---|---|
| **Basics** | Target **DEMO** · Duração **6 seconds** |
| **Fade Mode e Levels** | Escolha **Absolute** para definir o master em **−120 dB**. |
| **Curve** | Confirme que **Stop target when done** está ativado. |

![Inspecting a manually configured Fade in Basics, Levels and Curve](/Qlab-Scripts/wiki/Imagens/DEMO/02-check-fade.gif)

[Basics](/Qlab-Scripts/wiki/Imagens/DEMO/03-target.png) · [Levels](/Qlab-Scripts/wiki/Imagens/DEMO/04-level.png) · [Curve](/Qlab-Scripts/wiki/Imagens/DEMO/05-curve.png)

*Este Fade de referência foi configurado manualmente. A imagem de Levels mostra o fader no mínimo (−INF). O Recall solicita −120 dB.*

<details>
<summary>Veja como o Add Cue cria diferentes tipos de cue</summary>

A gravação usa uma cue de áudio chamada **Demo**. Procure **FadeOut and Stop**. As demais cues vêm de outros presets.

![Add Cue presets creating several cues from Demo, including FadeOut and Stop](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Add%20Cue.gif)

</details>

## 🧪 Personalize a duração

Quer um fade mais lento? Duplique o Recall e abra a aba **Script** da cópia. Substitua a duração de seis segundos pela linha abaixo.

```applescript
set FADE_DURATION to 10
```

![Changing FADE_DURATION from 6 to 10 in the Script tab](/Qlab-Scripts/wiki/Imagens/DEMO/08-change-duration.gif)

Compile a cópia, atribua outro atalho e teste em **DEMO**. O novo atalho deve sugerir **10 segundos**.

[Aprenda a personalizar um preset →](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset)

## Próximos passos

| Eu quero... | Explorar |
|---|---|
| Criar outros tipos de cue | [Add Cue](/Qlab-Scripts/pt/docs/Add-Cue/) |
| Ajustar os níveis de áudio | [Set Level](/Qlab-Scripts/pt/docs/Set-Level/) |
| Organizar uma cena | [Add Section Heading](/Qlab-Scripts/pt/docs/Add-Section-Heading/) |
| Trabalhar mais rápido | [Atalhos de teclado](/Qlab-Scripts/pt/docs/Templates/#atalhos-de-teclado-e-gatilhos) |
| Procurar outra tarefa | [Ver todos os scripts](/Qlab-Scripts/pt/docs/Scripts/) |
