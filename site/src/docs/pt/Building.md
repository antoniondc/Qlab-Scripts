[Início](/Qlab-Scripts/pt/docs/Home/) › [Sumário](/Qlab-Scripts/pt/) › Desenvolvimento

# 🏗️ Compilar e testar o Manager

Compila o Manager da pasta de origem abaixo. Use um novo caminho de saída. A interface requer o dicionário QLab 5 no `/Applications/QLab.app`.

O nome do diretório Manager termina com um espaço. Mantenha- o dentro das aspas. A partir da raiz do repositório, inspeccione o `Build.sh` e execute os comandos relevantes.

```sh
cd "Tools/QLab Advanced Scripts Manager /Source"
bash ../../../.tests/apps/manager/settings-and-git.sh
bash ../../../.tests/apps/manager/source-and-templates.sh
bash ../../../.tests/apps/manager/partial-compilation.sh
bash ../../../.tests/apps/manager/workspace-versions.sh
bash Build.sh "$(mktemp -d)/QLab Advanced Scripts Manager.app"
```

| Arquivo | Responsabilidade |
|---|---|
| Principal Manager AppleScript | Interface AppKit, preferências, revisões e edições workspace |
| `ManagerBackend.sh` | Obter, instantâneo, palco, comparar, aplicar, desinstalar e retroceder |
| `ImportNotes.applescript` | Leia metadados através do Utilities e retorne linhas para o Manager |
| `Build.sh` | Reúna o aplicativo e os recursos |

Use os scripts de teste para validação da tabela. Verifique o aplicativo real separadamente contra um workspace descartável. Verifique se a infraestrutura empacotada corresponde à fonte revisada.
