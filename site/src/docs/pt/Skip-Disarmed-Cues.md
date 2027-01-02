[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Cue](/Qlab-Scripts/pt/docs/Scripts/#cue)

# 🎬 Skip Disarmed Cues

Enviar GO e avançar passado desarmadas cues na lista atual.

## 🚀 Início rápido

**Seleção** — A cue list ativa e a posição do playhead. No primeiro teste, vincule a seleção à reprodução.

> [!WARNING]
> O script envia GO. A posição do playhead pode diferir da seleção atual. Evite associar o mesmo atalho a outra ação que também envie GO.

1. Coloque um Memo armado, um Memo desarmado e outro Memo armado em uma lista de testes.
2. Defina o playhead no primeiro.
3. Execute **Skip Disarmed Cues** Uma vez.

**Resultado esperado**

O primeiro Memo corre. A travessia salta o Memo desarmado e pára na próxima entrada armada.

## Como funciona

O QLab 4 move a seleção após o GO. O QLab 5 lê e move diretamente a posição de reprodução. Com a seleção independente, a cue e o playhead destacados podem diferir.

## 🧪 Exemplos e configuração

### Verifique um playhead independente

Numa cópia de ensaio, desvincule a seleção e reprodução. Repita o teste de três memorandos e compare ambos os indicadores. No QLab 4 restaure a seleção ligada antes de confiar no próximo GO.

## 🔗 Recall

**Modo de execução** — Conforme a configuração do workspace.

Fonte do Recall · [Skip Disarmed Cues](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Skip%20Disarmed%20Cues.applescript)

## Solução de problemas

**Dois cues correr inesperadamente.** Remova qualquer ligação GO duplicada do gatilho e verifique as configurações de auto-continuação e auto-seguimento.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Skip Disarmed Cues](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Cue/Inspector/Basics/Skip%20Disarmed%20Cues.applescript) | QLab 4 | `Cue/Inspector/Basics/Skip Disarmed Cues.scpt` |
| [Skip Disarmed Cues](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Cue/Inspector/Basics/Skip%20Disarmed%20Cues.applescript) | QLab 5 | `Cue/Inspector/Basics/Skip Disarmed Cues.scpt` |

Créditos · Mic Pool / Refactorado por Antonio Nunes

</details>

## Scripts relacionados

[QLab Multi Toggle](/Qlab-Scripts/pt/docs/QLab-Multi-Toggle/) · [Re-Target Files](/Qlab-Scripts/pt/docs/Re-Target-Files/) · [Reveal target audio file in finder](/Qlab-Scripts/pt/docs/Reveal-target-audio-file-in-finder/) · [Set Color](/Qlab-Scripts/pt/docs/Set-Color/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
