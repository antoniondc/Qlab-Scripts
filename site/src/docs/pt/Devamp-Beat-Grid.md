[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Ferramentas](/Qlab-Scripts/pt/docs/Scripts/#ferramentas)

# 🛠️ Devamp Beat Grid

Crie marcadores slice espaçados regularmente para uma gravação de tempo constante.

## 🚀 Início rápido

**Seleção** — Uma cue Audio ou Video parada e descarregada, com velocidade 1, início em zero, sem slices nem repetições.

> [!WARNING]
> Trabalhe em uma cópia. A operação grava marcadores de slice.

1. Duplique a origem cue.
2. Execute **Devamp Beat Grid** em Edit Mode e escolher **Manual**.
3. Digite os valores do exemplo abaixo.
4. Reveja a contagem de arquivos e marcadores antes de aplicar.

**Resultado esperado**

Para o exemplo, cortes interiores consecutivos são de dois segundos de diferença. Cada marcador slice tem uma contagem de jogo de um.

## Como funciona

A grade inicia-se em milissegundos em uma origem relativa a arquivos. O intervalo em segundos é o número de batidas entre cortes multiplicados por 60 e divididos por BPM. A opção de análise usa Python 3 e FFmpeg para estimar um pulso.

## 🧪 Exemplos e configuração

### Coloque um corte em cada barra em 4/4

Use uma gravação de 120 BPM por mais de oito segundos. **120** para BPM, **0** para a origem e **4** Se a primeira descida ocorrer 250 ms no arquivo, use **250** como origem de uma cópia nova.

## 🔗 Recall

**Modo de execução** — Apenas Edit Mode.

Fonte do Recall · [Devamp Beat Grid](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Devamp%20Beat%20Grid.applescript)

## Solução de problemas

**Cortes derivam da música.** Verifique se há um tempo meio ou duplo. Identifique o seu downbeat real. Uma grade fixa não pode seguir as mudanças de tempo.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminhos de instalação</strong></summary>

| Origem | Plataforma | Arquivo instalado |
|---|---|---|
| [Devamp Beat Grid](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/Tools/Devamp%20Beat%20Grid.applescript) | QLab 4.7+ | `Tools/Devamp Beat Grid.scpt` |
| [Devamp Beat Grid](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/Tools/Devamp%20Beat%20Grid.applescript) | QLab 5 | `Tools/Devamp Beat Grid.scpt` |

Créditos · Antonio Nunes

</details>

## Scripts relacionados

[Marker Tools](/Qlab-Scripts/pt/docs/Marker-Tools/) · [Loop Cue](/Qlab-Scripts/pt/docs/Loop-Cue/)

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
