[Início](/Qlab-Scripts/pt/docs/Home/) › [Aplicativos](/Qlab-Scripts/pt/docs/Home/#aplicativos)

# 🖥️ QLab Exchange

Converta uma cópia de um workspace offline entre QLab 3 (`.cues`), QLab 4 (`.qlab4`) e QLab 5 (`.qlab5`).

## 🚀 Início rápido

**Seleção** — Um workspace de origem e um novo destino. Mantenha o original junto das mídias.

> [!WARNING]
> O conversor não copia os arquivos de mídia. Abra a cópia offline e confira o roteamento antes de conectar as saídas.

1. No macOS 13 ou posterior, abra o `Tools/QLabExchange/QLab Exchange.app`. O motor empacotado utiliza o `/usr/bin/python3` com o `plistlib.UID` das Ferramentas da Apple Command Line.
2. Selecione a fonte workspace. O Exchange lê o formato do conteúdo do arquivo. Escolha a família de destino e verifique a versão proposta.
3. Mantenha o `Modelos locais` ao lado da aplicação. Os modelos privados 3.2.15 e 4.6.10 estão fora do controlo de versão. Se um modelo não estiver disponível, use o seu próprio workspace nativo com o comando abaixo.
4. Salvar para um destino novo. O catálogo local usa 5.6.5 para 5.6.6 e 4.6.10 para 4.6.11-12. Quando os formatos já correspondem, o aplicativo oferece uma cópia.

**Resultado esperado**

Um workspace separado é escrito para a versão escolhida. Abra-o na versão QLab alvo e confirme a lista de cues esperada.

![QLab Exchange in use](/Qlab-Scripts/wiki/Imagens/Captura%20de%20Tela%202026-12-30%20%C3%A0s%2023.13.18.png)

## Como funciona

O Exchange lê o formato de origem do arquivo. Um modelo de destino fornece a estrutura de destino. Os formatos correspondentes podem ser copiados directamente.

## 🧪 Exemplos e configuração

### Use sua própria base workspace

Abra o `Converter.command` e escolha o código- fonte primeiro, depois uma base nativa da versão alvo. O resultado padrão fica ao lado do código- fonte com um sufixo de versão. Para indicar um resultado diferente, execute este exemplo no `Tools/QLabExchange` com o Python 3. 8 ou posterior.

```sh
python3 Engine/convert.py "Show.qlab5" "Base.qlab4" "Show converted.qlab4"
```

Use um novo destino. O resultado herda a identidade base workspace, os modelos patches, e a configuração da rede. A mídia permanece externa. Inclua o grupo representativo, o fade e a cue de áudios na base.

Abra a cópia offline. Verifique alvos diretos, IDs literais em scripts ou OSC, roteamento, efeitos e comportamento do grupo. Uma conversão estrutural não prova a equivalência de reprodução. Veja o [converter source](https://github.com/antoniondc/Qlab-Scripts/tree/master/Tools/QLabExchange).

Para fades mais antigos indo para QLab 5, inclua um Fade na base. Ao converter para uma versão mais antiga, verifique se as rotas de áudio que caíram para patch 1. QLab 3 usa IDs numéricos, então reveja scripts e mensagens OSC que incorporam identificadores após a conversão.

As seis direções de conversão têm testes estruturais. Apenas a rota 5 → 4 tem uma comparação documentada com uma conversão anterior aberta no QLab 4.7. Ensaie a cópia convertida em sua versão alvo antes de usar.

## Solução de problemas

**Nenhum modelo está disponível.** Crie uma base nativa workspace na versão de destino. Inclua as configurações representativas cues e patch, e tente o comando acima.

**A mídia está offline.** Mantenha as pastas de mídia com o projeto e verifique os alvos do arquivo na cópia convertida.

## 🛠️ Arquivos de origem e créditos

[Application source and documentation](https://github.com/antoniondc/Qlab-Scripts/tree/master/Tools/QLabExchange)

## Scripts relacionados

[Re-Target Files](/Qlab-Scripts/pt/docs/Re-Target-Files/) · [Apply Cue Template](/Qlab-Scripts/pt/docs/Apply-Cue-Template/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
