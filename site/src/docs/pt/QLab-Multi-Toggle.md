[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 QLab Multi Toggle

Alterar braços, bandeira ou estados de carga automática em uma seleção ou resultado de pesquisa.

## 🚀 Início rápido

**Seleção** — Uma ou mais cues. O QLab 5 também oferece a opção Skip If Disarmed.

> [!WARNING]
> Defina `MULTITOGGLE_SCOPE_SELECTED_ONLY` para restringir a seleção. Confira as cues com estados diferentes antes de alterar Armed.

1. Selecione dois testes cues sem flagged.
2. Executar **Toggle Flag** com o popup de busca desligado.
3. Faz isso uma segunda vez.

**Resultado esperado**

Ambos as cues estão marcados na primeira passagem e liberados na segunda.

![Running Multi Toggle on a cue list](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/QLab%20Multi%20Toggle.gif)

## Como funciona

Com o modo relativo desligado, qualquer cue ativado desliga o lote inteiro. Se todos estiverem desligados, o lote liga-se. O modo relativo inverte cada cue individualmente.

## 🧪 Exemplos e configuração

### Inverter uma seleção mista por número

Em um workspace de ensaio, [duplique o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) **Toggle Flag**. **Script** aba, edite estas configurações acima da chamada da biblioteca. Remova o `--` principal das atribuições comentadas e compile a cópia.

```applescript
set CUE_PROPERTY to "flagged"
set RELATIVE_MODE to true
set MULTITOGGLE_POPUP to true
set MULTITOGGLE_EXACT_MATCH to true
set MULTITOGGLE_SCOPE_SELECTED_ONLY to true
```

Utilização **Toggle Flag**. Selecione cues **021** e **022** com estados de bandeira opostos. Digite `021,022` no prompt. Verifique se as bandeiras trocam. Mantenha os zeros iniciais. Um único número exato tem prioridade sobre uma pesquisa de nomes.

### Verifique o QLab 5 preset

Em **Toggle Skip If Disarmed**, a fonte atual lê `EDIT_ONLY to true` sem a palavra-chave de atribuição. Antes de confiar na restrição, use `set EDIT_ONLY to true` em uma cópia de teste e verifique o modo. A implementação QLab 4 não suporta esta propriedade.

## 🔗 Presets de Recall

| Recall | Ação | Modo de execução | Configurações predefinidas |
| --- | --- | --- | --- |
| [Toggle Arm](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Toggle%20Arm.applescript) | Alternar braço. | Conforme a configuração do workspace | `CUE_PROPERTY="armed"`<br>`RELATIVE_MODE=false` |
| [Toggle Autoload](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Toggle%20Autoload.applescript) | Alternar Carregar automaticamente. | Conforme a configuração do workspace | `CUE_PROPERTY="autoload"`<br>`RELATIVE_MODE=false` |
| [Toggle Flag](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Toggle%20Flag.applescript) | Alternar bandeira. | Conforme a configuração do workspace | `CUE_PROPERTY="flagged"`<br>`RELATIVE_MODE=false` |
| [Toggle Skip If Disarmed](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Toggle%20Skip%20If%20Disarmed.applescript) | Alternar Ignorar se Desarmado apenas no QLab 5. | Verifique a configuração do Edit Mode | `CUE_PROPERTY="skipdiarm"`<br>`RELATIVE_MODE=false` |

## Solução de problemas

**O jogo cues errado.** Verifique a opção de seleção e a correspondência exata. As pesquisas sem restrições podem afetar as cues fora da seleção.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [QLab Multi Toggle](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Basics/QLab%20Multi%20Toggle.applescript) | QLab 4 | `Cue/Inspector/Basics/QLab Multi Toggle.scpt` |
| [QLab Multi Toggle](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Basics/QLab%20Multi%20Toggle.applescript) | QLab 5 | `Cue/Inspector/Basics/QLab Multi Toggle.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Re-Target Files](/Qlab-Scripts/pt/docs/Re-Target-Files/) · [Reveal target audio file in finder](/Qlab-Scripts/pt/docs/Reveal-target-audio-file-in-finder/) · [Set Color](/Qlab-Scripts/pt/docs/Set-Color/) · [Skip Disarmed Cues](/Qlab-Scripts/pt/docs/Skip-Disarmed-Cues/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
