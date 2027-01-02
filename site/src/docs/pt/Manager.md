[Início](/Qlab-Scripts/pt/docs/Home/) › [Sumário](/Qlab-Scripts/pt/) › Desenvolvimento

# 🛠️ Scripts Manager

O Manager prepara uma atualização da biblioteca no disco. Importar ou atualizar um Recall muda uma Script Cue em um workspace. Teste essas operações de forma independente para que você possa dizer qual passo falhou.

Para configurar, veja [Instalação e atualização](/Qlab-Scripts/pt/docs/Installation/). Para compilar a partir da origem, siga [Compilação](/Qlab-Scripts/pt/docs/Building/).

## Entender uma atualização

| Arquivo na pasta Source do Manager | O que verificar |
|---|---|
| `QLab Advanced Scripts Manager.applescript` | Controles do AppKit, diálogos de revisão e edições do workspace |
| `ManagerBackend.sh` | Staging, planos, manifestos, aplicação e recuperação |
| `ImportNotes.applescript` | Metadados lidos através do Utilities |
| `Build.sh` | Recursos incluídos no aplicativo |

## Controles do Manager

[Ver as opções de Settings](/Qlab-Scripts/pt/docs/Installation/)

[Ver os controles de Workspace](/Qlab-Scripts/pt/docs/Installation/#recalls-incorporados-no-qlab)

- **Settings** → Selecione a origem e a versão do QLab.
- **Overview** → Revise o plano de instalação.
- **Apply** → Aplique o plano à biblioteca.
- **Workspace** → Verifique os Recalls do workspace.
- Identifique os Recalls ausentes e os que foram modificados.
- Importe os Recalls ausentes e revise as alterações.
- Confira o resultado no QLab e salve o workspace.

| Área | O que verificar |
|---|---|
| Overview | Itens instalados, origem, versão detectada, backup mais recente e [plano de atualização](/Qlab-Scripts/pt/docs/Installation/#ler-o-plano-de-atualização) |
| Workspace | [Importar um Recall](/Qlab-Scripts/pt/docs/Installation/#recalls-incorporados-no-qlab), comparar o código e [proteger ou atualizar](/Qlab-Scripts/pt/docs/Installation/#atualizar-um-show) |
| Settings | Origem, branch, versão do pacote, inclusão de Recalls, botão opcional Import Files, caminhos protegidos e [recuperação](/Qlab-Scripts/pt/docs/Recovery/) |
| Log | Ative **Show Log tab** para acompanhar downloads, falhas de compilação e resultados da instalação. |

**Refresh status** consulta o estado local. **Install / Update** prepara uma nova comparação. Para testar outra branch, selecione [seu fork](/Qlab-Scripts/pt/docs/Contributing/) como origem.


## Dependências do Show Logger e do Cue Expiration

Use uma cópia do repositório com `Scripts` e `Tools`. Confira os arquivos preparados para a versão escolhida. No QLab 5, procure `V5/Tools/Show Logger Runtime`, `exp-engine.pl` e `exp-monitor.pl` na pasta Tools da versão.

- **Prepare** — Verifique se Python 3.9+, clang e Swift estão disponíveis. As dependências ausentes devem parar a preparação antes das alterações da biblioteca instalada.
- **Apply** — Encerre a gravação e evite executar scripts durante a atualização. Confira o registro do launcher de URLs e configure o OSC separadamente para cada workspace.
- **Recover** — Compare o runtime com o manifesto. Preserve gravações, sessões e arquivos `exports.json` personalizados em Application Support.

## Plano pendente

Se a aplicação do plano falhar, confira o erro e tente **Apply Reviewed Update** novamente. O plano permanece disponível após usar Refresh status ou reabrir o Manager. Alterações em Settings valem para o próximo plano. **Discard plan** descarta a revisão pendente sem desfazer mudanças já aplicadas. Se a biblioteca ou os arquivos preparados mudarem, gere outro plano. Feche o QLab antes de desinstalar ou reverter a instalação.
