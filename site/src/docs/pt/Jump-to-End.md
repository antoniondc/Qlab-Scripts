[Início](/Qlab-Scripts/pt/docs/Home/) › [Scripts](/Qlab-Scripts/pt/docs/Scripts/) › [Visualização](/Qlab-Scripts/pt/docs/Scripts/#visualização)

# 👁️ Jump to End

Ensaiar uma transição pulando a maioria de um pré-espera ou pulando perto do final de uma cue que tem um pós-espera.

## 🚀 Início rápido

**Seleção** — Uma ou mais cues com duração definida, como Audio ou Video. O script tenta carregar e iniciar todas as cues selecionadas.

> [!WARNING]
> Todas as cues selecionadas serão iniciadas. Confira os níveis de saída e as ações automáticas. Se os dois tempos de espera forem zero, a reprodução começa do início.

1. Em um workspace de ensaio, selecione uma cue de áudio de 60 segundos sem pré-espera e um positivo pós-espera.
2. Execute **Jump to End**.
3. Assista à posição de reprodução e verifique a ação a seguir.

**Resultado esperado**

QLab carrega a cue em aproximadamente 59,94 segundos e inicia-o. A espera posterior determina qual regra se aplica. Seu comprimento não define a posição de carga.

## Como funciona

O script avalia cada cue selecionada separadamente e usa a primeira regra de correspondência.

| Tempo Cue | Posição Load |
|---|---|
| Pré-espera positiva | 99,9% da espera prévia |
| Sem espera prévia e uma espera positiva pós-espera | 99,9% da duração de cue |
| Nem a espera é positiva | 0 segundos |

## 🧪 Exemplos e configuração

### Compare duas maneiras de pular adiante

O Recall não tem nenhuma configuração de deslocamento. Configure o tempo em uma cue de áudio duplicado no QLab's **Basics** tab. Use uma cue de 60 segundos e verifique os níveis de saída antes de cada teste.

1. Definir **Pre-wait** a 20 segundos e **Post-wait** a 1 segundo. Acione **Jump to End**. QLab carrega cerca de 19,98 segundos para o pré-espera, pouco antes do início do áudio.
2. Pare a cue. Definir **Pre-wait** para zero e manter **Post-wait** Ativar o mesmo Recall novamente. QLab agora carrega cerca de 59,94 segundos no áudio.

O pré-espera positivo tem prioridade no primeiro teste. A mudança do pós-espera de 1 para 2 segundos no segundo teste deixa a posição de carga inalterada.

## 🔗 Recall

O [Jump to End](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/Recall%20Script/Jump%20to%20End.applescript) usa a política de execução do workspace. O mesmo Recall lida com todos os três casos de tempo. Ele usa os padrões da biblioteca ou do script.

## Solução de problemas

- **O cue joga desde o início.** Verifique se ambas as esperas são zero.
- **Só a espera foi ignorada.** Uma pré-espera positiva tem prioridade. Use uma cópia de ensaio com zero pré-espera e uma positiva pós-espera para testar o final.

## 🛠️ Arquivos de origem e créditos

<details>
<summary><strong>Ver arquivos de origem, créditos e caminho de instalação</strong></summary>

Arquivos de origem · [QLab 4](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V4/View/Jump%20to%20End.applescript) · [QLab 5](https://github.com/antoniondc/Qlab-Scripts/blob/master/Scripts/V5/View/Jump%20to%20End.applescript)

Créditos · Antonio Nunes

Arquivo instalado · `View/Jump to End.scpt`

</details>

## Scripts relacionados

- [Navigate Cues](/Qlab-Scripts/pt/docs/Navigate-Cues/) — Mova-se através da lista de cues.
- [Show Mode](/Qlab-Scripts/pt/docs/Show-Mode/) — Reveja as configurações de execução antes do ensaio.
- [Undo Go](/Qlab-Scripts/pt/docs/Undo-Go/) — Reveja as opções após acionar uma cue.

---

[Referência de scripts](/Qlab-Scripts/pt/docs/Scripts/) · [Personalizar um preset](/Qlab-Scripts/pt/docs/Recalls/#personalizar-um-preset) · [Solução de problemas](/Qlab-Scripts/pt/docs/Recovery/) · [Compatibilidade](/Qlab-Scripts/pt/docs/Compatibility/)
