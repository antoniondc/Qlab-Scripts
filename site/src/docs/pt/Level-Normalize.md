[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Level Normalize

Medir o volume e aplicar um ajuste de ganho em posições de matriz selecionadas.

## 🚀 Início rápido

**Seleção** — Cues Audio no QLab 4. O QLab 5 também aceita cues Video com áudio mensurável.

> [!WARNING]
> Silencie as saídas antes de aplicar o ganho. Confira o headroom e as posições selecionadas na matriz antes de ouvir.

1. Saídas mudas.
2. Selecione um pequeno teste cue e acionar **Level normalization** com as configurações abaixo.
3. Inspecione Notas e a matriz de áudio.

**Resultado esperado**

A correção de medição e ganho aparece em Notas para uma cue analisado com sucesso.

![Level Normalize in use](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Gravacao-230355.gif)

## Como funciona

Audio medição chama `/usr/local/bin/r128x-cli`. Verifique esse caminho exato. QLab 5 usa FFmpeg para análise de vídeo. A análise pode exigir um WAV decodificado. A implementação lê `AUTO_CONVERT_AUDIO` para conversão. O Recall fornecido expõe o nível de referência e as posições da matriz. Verifique o alvo original e deixe headroom para picos.

## 🧪 Exemplos e configuração

### Normalizar um estéreo cue a −24 LUFS

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Level normalization**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set REFERENCE_LEVEL to -24
set LEVEL_MATRIX_LIST to {{1, 0}, {2, 0}}
```

Para uma medição de −20 LUFS, a correção é -4 dB. Inspecione as linhas de entrada 1 e 2 e compare os itens `LUFS::` e `Adjust::`. Separadores decimais seguem a localização do Mac. No QLab 5, use `{{0, 0}}` para abordar o master. Os delegados QLab 4 ganham alterações para Set Level. Verifique as células afetadas antes de uma execução em lote.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Level normalization](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Level%20normalization.applescript)

Configurações predefinidas

- `LEVEL_MATRIX_LIST` = `{{1, 0}, {2, 0}}`

## Solução de problemas

**Não aparece nenhuma medição.** Verifique o executável de análise, o acesso ao arquivo, o fluxo de áudio e o sinal disponível. O material silencioso pode não ter nenhuma medição utilizável.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Level Normalize](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Audio%20Level/Level%20Normalize/Level%20Normalize.applescript) | QLab 4.7+ | `Cue/Inspector/Audio Level/Level Normalize/Level Normalize.scpt` |
| [Level Normalize](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Audio%20Level/Level%20Normalize/Level%20Normalize.applescript) | QLab 5 | `Cue/Inspector/Audio Level/Level Normalize/Level Normalize.scpt` |

Créditos · Mic Pool (refeito por Antonio)

</details>

## Scripts relacionados

[Set Level](/Qlab-Scripts/pt/docs/Set-Level/) · [Media Convert](/Qlab-Scripts/pt/docs/Media-Convert/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
