## Preparação a partir dos fontes

Na pasta desta ferramenta, com QLab 5 em /Applications/QLab.app, compile os dois auxiliares antes de abrir o launcher. Use uma cópia limpa para preservar compilações anteriores.

```sh
osacompile -o Manager.scpt Manager.applescript
osacompile -o Bundle.scpt Bundle.applescript
```

O menu chama Bundle 2.1. O arquivo Bundle & organize 2.1.1 é uma variante separada para QLab 5. O Recall da suíte continua na versão 1.1.1.

# Bundle Manager

Abra Bundle Manager.command no Finder. Mantenha os arquivos desta pasta juntos. O menu usa o Terminal e o Python 3 das ferramentas de linha de comando da Apple. Autorize a automação do QLab se o macOS pedir. O QLab 5 fornece os ícones. A pasta Backups não ativa backups automáticos.

Salve a workspace, deixe-a na frente em Edit e evite editar durante a operação. Faça o primeiro teste numa cópia do projeto.

## Limpeza

Escolha 2 e o escopo. Abra previamente as workspaces e backups que deseja proteger, na versão correspondente, mantendo o show principal na frente. O segundo escopo inclui .qlab4 e .qlab5 diretamente na pasta. O terceiro também procura versões em Backups e subpastas. Documentos fechados incluídos ou alvos ausentes bloqueiam a limpeza. O script consulta o estado aberto, inclusive mudanças ainda não salvas. Ele considera Audio, Video e MIDI File. Referências em scripts, outros projetos e aplicativos externos ficam fora da análise.

Revise os candidatos nas pastas Audio, Video e MIDI e suas subpastas. Arquivos ocultos, links simbólicos e extensões fora da lista MEDIA são ignorados. Selecione números separados por espaços ou * e confirme com QUARENTENA. A segunda leitura confere se houve mudanças antes da transferência. O relatório e o manifesto ficam em Unused Media dentro de um lote datado. Use um volume com suporte a hard links, como APFS.

Para desfazer, escolha 3, selecione a pasta que contém o show e escolha o lote. Arquivos alterados ou com conflito ficam na quarentena. Se ocorrer uma interrupção, restaure o lote parcial pelo mesmo menu. Não edite o manifesto.

## Outras opções

1 abre o Bundle original da versão 2.0. Copiar é a opção recomendada. Mover salva a workspace e envia originais à Lixeira sem examinar outras versões.
4 compara tamanhos e SHA-256 e apenas lista duplicatas. 5 permite selecionar manualmente um arquivo por cue ausente. 6 cria cues na lista ativa conforme a pasta. Confira e salve após 5 ou 6. 7 aplica os ícones mesmo às pastas existentes.
