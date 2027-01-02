[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Re-Target Files

Substituir a mídia ou reconectar arquivos existentes sem reconstruir a lista de cues.

## 🚀 Início rápido

**Seleção** — Em um workspace salvo, selecione cues Audio ou Video ou cues de controle que levem a elas.

> [!WARNING]
> Confira os nomes duplicados na busca em subpastas. REPLACE usa um arquivo substituto. RELINK pesquisa uma pasta. ALL_INSTANCES inclui as cues com o mesmo tipo de mídia e caminho completo. Ouça o resultado antes de salvar.

1. Trabalhar em um projeto duplicado.
2. Executar **Re-Target Files** e escolher **RELINK**.
3. Escolha a pasta com a mídia original e inspecione o caminho do arquivo resultante.

**Resultado esperado**

A cues correspondeu aos arquivos localizados. Verifique cada ocorrência quando os nomes de arquivos forem repetidos.

## Como funciona

O RELINK procura os arquivos existentes recursivamente. O REPLACE copia os meios escolhidos na pasta de áudio ou vídeo do projeto. Os arquivos idênticos podem ser reutilizados e os nomes em conflito recebem um sufixo numerado.

## 🧪 Exemplos e configuração

### Restrinja um novo link para a seleção

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Re-Target Files**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set RETARGET_MODE to "RELINK"
set RETARGET_SCOPE to "SELECTED"
```

Selecione uma cue com uma localização original conhecida e deixe outra não selecionada. Escolha a pasta de pesquisa e confirme apenas as alterações de destino selecionadas. Restaure o `"ASK"` para escolher a operação de cada vez.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Re-Target Files](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Re-Target%20Files.applescript)

Configurações predefinidas

- `RETARGET_MODE` = `"ASK"`
- `RETARGET_SCOPE` = `"SELECTED"`

## Solução de problemas

**Um cue aponta para a gravação errada.** Verifique os nomes de arquivos duplicados nas subpastas. Tente novamente com uma pasta de pesquisa mais estreita em uma cópia limpa.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Re-Target Files](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Basics/Re-Target%20Files.applescript) | QLab 4 | `Cue/Inspector/Basics/Re-Target Files.scpt` |
| [Re-Target Files](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Basics/Re-Target%20Files.applescript) | QLab 5 | `Cue/Inspector/Basics/Re-Target Files.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[QLab Multi Toggle](/Qlab-Scripts/pt/docs/QLab-Multi-Toggle/) · [Reveal target audio file in finder](/Qlab-Scripts/pt/docs/Reveal-target-audio-file-in-finder/) · [Set Color](/Qlab-Scripts/pt/docs/Set-Color/) · [Skip Disarmed Cues](/Qlab-Scripts/pt/docs/Skip-Disarmed-Cues/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
