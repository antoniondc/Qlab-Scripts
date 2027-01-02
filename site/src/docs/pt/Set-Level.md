[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Set Level

Ajuste o ganho cue por uma quantidade fixa ou defina um nível exato. Use as alterações relativas para preservar o equilíbrio entre cues. Para uma saída inteira patch, veja [Main Volume no QLab 5](#main-volume-no-qlab-5).

## 🚀 Início rápido

**Seleção** — Uma ou mais cues **Audio**, **Video**, **Mic** ou **Fade**. Também é possível selecionar uma cue como **Start** que aponte diretamente para uma delas. O script ignora Groups.

> [!WARNING]
> O valor absoluto substitui o ganho atual em cada posição indicada na matriz. Confira a seleção antes de aumentar os níveis.

1. Mude as saídas para o primeiro teste. Verifique os níveis cues’ master selecionados no [audio matrix](/Qlab-Scripts/pt/docs/Recalls/#matriz-de-áudio).
2. Execute **Set level delta**. Digite `@-2.5` para baixar cada master em 2,5 dB, ou `!-10` para definir cada master em −10 dB.
3. Compare os níveis resultantes no Inspector.

**Resultado esperado**

A partir de −10 dB e −6 dB, o ajuste relativo produz −12,5 dB e −8,5 dB. O ajuste absoluto define-se em −10 dB.

![Adjusting cue levels in QLab](/Qlab-Scripts/wiki/Imagens/QLab%20GIFs/Gravacao-000709.gif)

## Como funciona

O endereço presets fornecido para a cue master. Um Recall personalizado pode abordar posições de matriz específicas. Se vários cues selecionadas apontarem para o mesmo alvo suportado, Set Level muda- o uma vez. Segue apenas um link de destino.

## 🧪 Exemplos e configuração

Em uma duplicata workspace, [copie o Recall](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) e abrir o seu **Script** aba no Inspector. Edite as linhas correspondentes acima da chamada da biblioteca. Remova o `--` principal para habilitar uma configuração comentada. Compile a cópia e depois teste- a no Edit Mode. A cópia substitui os padrões da biblioteca.

### Baixa uma mistura em 2,5 dB sem uma chamada

Utilização **Set level -2.5** para uma mudança única. Para fazer o seu próprio ajuste fixo, copie **Set level delta** e editar estas quatro linhas.

```applescript
set LEVEL_MATRIX_LIST to {{0, 0}}
set RELATIVE_MODE to true
set LEVEL_DB to -2.5
set LEVEL_POPUP to false
```

A posição da matriz `{0, 0}` seleciona a cue master. Selecione dois cues em −6 dB e −10 dB e desencadeie a cópia uma vez. Seus mestres devem ler −8,5 dB e −12,5 dB. A diferença de 4 dB permanece intacta.

### Definir cada master selecionado para −10 dB

Faça uma segunda cópia do ajuste fixo acima. Mantenha a posição do master e as configurações de contexto. Altere apenas estas duas linhas.

```applescript
set RELATIVE_MODE to false
set LEVEL_DB to -10
```

Mude as saídas antes de testar. Ative a segunda cópia no mesmo cues. Ambos os mestres devem agora ler −10 dB. Para outros níveis absolutos comuns, **Set level -120** conjuntos −120 dB e **Set level +0 Absolute** conjuntos 0 dB.

### Escolha um nível de cada vez

Usar o original **Set level delta** ou alterar `LEVEL_POPUP` para `true` na sua cópia. Start em −6 dB e redefinir a cue para esse nível antes de cada teste.

| Digite | Operação | Resultado |
|---|---|---|
| `@-10` | Subtrair 10 dB | −16 dB |
| `!-10` | Definir um nível exato | −10 dB |

Um número simples usa o modo mostrado na prompt.

### Ajustar um alvo da lista de apresentação

Selecione uma cue Start que aponte para um Video cue e ative **Set level +1**. Verifique o Video cue’s master. Selecionando ambos cues na mesma operação ainda adiciona apenas 1 dB.

## 🔗 Presets de Recall

**Modo de execução** — Todos os nove Set Level Recalls herdam a política de execução workspace.

Todos os nove endereços presets da cue master (`LEVEL_MATRIX_LIST={{0, 0}}`). Selecione um nome Recall para abrir sua fonte.

| Recall | Finalidade | Configurações predefinidas |
|---|---|---|
| [Set level +0 Absolute](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Set%20level%20%2B0%20Absolute.applescript) | Configura o master para 0 dB. | `LEVEL_DB=0`<br>`RELATIVE_MODE=false` |
| [Set level +1](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Set%20level%20%2B1.applescript) | Aumentar o master em 1 dB. | `LEVEL_DB=1`<br>`RELATIVE_MODE=true` |
| [Set level +10](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Set%20level%20%2B10.applescript) | Aumentar o master em 10 dB. | `LEVEL_DB=10`<br>`RELATIVE_MODE=true` |
| [Set level +2.5](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Set%20level%20%2B2.5.applescript) | Aumentar o master em 2,5 dB. | `LEVEL_DB=2.5`<br>`RELATIVE_MODE=true` |
| [Set level -1](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Set%20level%20-1.applescript) | Baixe o master em 1 dB. | `LEVEL_DB=-1`<br>`RELATIVE_MODE=true` |
| [Set level -10](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Set%20level%20-10.applescript) | Baixe o master em 10 dB. | `LEVEL_DB=-10`<br>`RELATIVE_MODE=true` |
| [Set level -120](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Set%20level%20-120.applescript) | Configura o master para −120 dB. | `LEVEL_DB=-120`<br>`RELATIVE_MODE=false` |
| [Set level -2.5](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Set%20level%20-2.5.applescript) | Baixe o master em 2,5 dB. | `LEVEL_DB=-2.5`<br>`RELATIVE_MODE=true` |
| [Set level delta](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Set%20level%20delta.applescript) | Pedir um nível relativo ou absoluto. | `LEVEL_DB=0`<br>`RELATIVE_MODE=true`<br>`LEVEL_POPUP=true` |

## Solução de problemas

- **O nível errado mudou.** Verifique as coordenadas da matriz e verifique se uma cue Start selecionada aponta para outra cue.

## Main Volume no QLab 5

[Main Volume](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Audio%20Level/Main%20Volume.applescript) é um script companheiro separado para QLab 5. Use **Set Level** para ajustar as cues individual. **Main Volume** para ajustar uma saída inteira patch sem selecionar cues.

> [!WARNING]
> O [Recall Main Volume](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Main%20Volume.applescript) altera o master do patch. Isso pode afetar todas as cues roteadas por ele.

Habilite o acesso TCP OSC local na porta `53000` e verifique se o ShowControl.py pode ser executado com Python 3. **Main Volume** e escolha o resultado quando solicitado. O ajuste padrão é - 1 dB. Digite `!-6` para um nível absoluto de - 6 dB. Pressione Voltar para aplicar ou Escape para cancelar.

O nível resultante deve estar entre -120 e 0 dB. As rodadas de exibição para uma posição decimal. Compare os níveis ao vivo e salvos durante o pré-voo Show Mode.

Pela **Main Volume** somente, deixe `PATCH_NAME` vazio para escolher entre várias saídas ou use `set PATCH_NAME to "OUT 1-2"` para selecionar uma saída única pelo nome. Seu preset permite `RELATIVE_MODE` e `LEVEL_POPUP` e define `LEVEL_DB` para `-1`.

**O Main Volume pára antes de se candidatar.** Verifique se o nome patch corresponde exatamente a uma saída e que o resultado permanece dentro do intervalo.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminho de instalação</strong></summary>

Arquivos de origem · [QLab 4](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Audio%20Level/Set%20Level.applescript) · [QLab 5](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Audio%20Level/Set%20Level.applescript)

Créditos · Antonio Nunes

Arquivo instalado · `Cue/Inspector/Audio Level/Set Level.scpt`

Inicializadores · `initLevelConfig()`

</details>

## Scripts relacionados

- [Add Cue](/Qlab-Scripts/pt/docs/Add-Cue/) — Crie um Fade para mudar o ganho ao longo do tempo.
- [Level Normalize](/Qlab-Scripts/pt/docs/Level-Normalize/) — Reveja as opções de normalização.
- [Apply Cue Template](/Qlab-Scripts/pt/docs/Apply-Cue-Template/) — Aplicar as configurações cue armazenadas.

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
