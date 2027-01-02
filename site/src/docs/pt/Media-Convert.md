[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Media Convert

Converta mídia selecionada ou extraia fluxos individuais para o projeto.

## 🚀 Início rápido

**Seleção** — Cues Audio ou Video em um workspace salvo. Use uma cópia de teste com mídias descartáveis.

> [!WARNING]
> A conversão substitui os arquivos de destino das cues. Faça backup do workspace e das mídias antes de converter.

1. Executar **Media Convert** com a janela de configuração ativada.
2. Escolha **AUTO** e um formato compatível.
3. Verifica o alvo do arquivo depois.

**Resultado esperado**

Pontos de conversão cada cue processado no arquivo de saída. Formatos automáticos são WAV para áudio e MOV para vídeo.

## Como funciona

A conversão muda os alvos do arquivo. A extração preserva o alvo fonte. Instale FFmpeg e FFprobe para vídeo e extração. A conversão automática de áudio tenta afconvert primeiro. As pastas do projeto reutilizam arquivos idênticos e nomes de arquivos conflitantes de números.

## 🧪 Exemplos e configuração

### Extrair áudio sem substituir o vídeo

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Media Convert**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set MEDIA_POPUP to false
set MEDIA_MODE to "EXTRACT_AUDIO"
set TARGET_FORMAT to "auto"
set BIT_DEPTH to "auto"
set SAMPLE_RATE to "auto"
set PREFERRED_TOOL to "ffmpeg"
```

Execute a cópia em um vídeo com um fluxo de áudio. Verifique se há uma nova cue de áudio por fluxo e verifique se o Video cue original ainda aponta para sua fonte. Defina o `MEDIA_POPUP` como verdadeiro para escolher a próxima operação de forma interativa.

### Escolha uma operação

| MEDIA_MODE | Resultado |
|---|---|
| AUTO | Converter de acordo com o tipo de cue. Formatos automáticos são WAV e MOV. |
| AUDIO | Substituir o alvo da cue de áudio. |
| VIDEO | Substitua o alvo do Video cue, incluindo o áudio quando disponível. |
| EXTRACT_AUDIO | Crie uma cue de áudio por fluxo de áudio. |
| EXTRACT_VIDEO | Crie um Video cue silencioso por fluxo de vídeo. |
| EXTRACT_SUBTITLES | Exportar fluxos de legendas suportados. Cada memorando contém o caminho exportado. |
| DEMUX | Exportar os fluxos de áudio, vídeo e legendas separadamente. A ferramenta recodifica os meios de comunicação. |

A extração preserva o alvo da cue de entrada. Os memorandos de legenda não exibem legendas cronometradas. Teste os codecs resultantes no Mac de reprodução. As faixas não suportadas podem interromper uma exportação e os arquivos já escritos permanecem disponíveis.

### Motores e arquivos

`PREFERRED_TOOL` aceita `"auto"`, `"afconvert"` ou `"ffmpeg"`. Conversão de áudio automática tenta afconvert primeiro. Instale FFmpeg e FFprobe para vídeo, extração e retorno. Saídas de áudio comuns incluem WAV, AIFF, FLAC, ALAC, AAC e MP3. As opções Video incluem MOV, MP4, MKV e WebM.

O padrão `SAMPLE_RATE` e `BIT_DEPTH` para `"auto"`. A precisão do código-fonte é usada quando reportado e suportado. O padrão de precisão do PCM desconhecido é de 24 bits. Os codecs perdidos têm suas próprias restrições.

A ferramenta usa as pastas de áudio e vídeo do projeto. Ele reutiliza arquivos idênticos e números de nomes de arquivos conflitantes. Para executar o conjunto sem acompanhamento `MEDIA_POPUP` para falso e atribuir o modo, formato e motor no Recall.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Media Convert](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Media%20Convert.applescript)

Configurações predefinidas

- `MEDIA_POPUP` = `true`
- `MEDIA_MODE` = `"AUTO"`
- `TARGET_FORMAT` = `"auto"`
- `BIT_DEPTH` = `"auto"`
- `SAMPLE_RATE` = `"auto"`
- `PREFERRED_TOOL` = `"auto"`

## Solução de problemas

**Uma exportação pára a meio caminho.** Verifique o suporte ao fluxo e as ferramentas instaladas. Os arquivos já escritos podem permanecer no disco. Teste os codecs resultantes no Mac de reprodução.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Media Convert](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Audio%20Level/Media%20Convert.applescript) | QLab 4 | `Cue/Inspector/Audio Level/Media Convert.scpt` |
| [Media Convert](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Audio%20Level/Media%20Convert.applescript) | QLab 5 | `Cue/Inspector/Audio Level/Media Convert.scpt` |
| [Audio Convert](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Audio%20Level/Audio%20Convert.applescript) | QLab 4 | `Cue/Inspector/Audio Level/Audio Convert.scpt` |
| [Audio Convert](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Audio%20Level/Audio%20Convert.applescript) | QLab 5 | `Cue/Inspector/Audio Level/Audio Convert.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Re-Target Files](/Qlab-Scripts/pt/docs/Re-Target-Files/) · [Level Normalize](/Qlab-Scripts/pt/docs/Level-Normalize/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
