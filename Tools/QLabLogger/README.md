# Show Logger

Para o QLab 3.2.15 use o Manager 0.1.30 ou siga as instruções de instalação avulsa no guia. Para selecionar a versão pelo Terminal, use `./Iniciar.command --qlab-version 3`.

No QLab 5, abra **Iniciar.command** para escolher o projeto e iniciar o registro. Consulte o [guia de instalação e uso](Docs/Guia.md) antes de executar **Instalar.command** ou **Configurar Workspace.command**.

- **Engine** contém o gravador, as opções de exportação e os utilitários de instalação.
- **Native** contém os AppleScripts, o leitor MIDI e o emissor de marcadores.
- **Web** contém o modelo HTML dos relatórios.
- **.tests/apps/logger** contém os testes automatizados.
- **Docs** contém o guia completo.

Execute os exemplos do guia e os testes a partir desta pasta.

```sh
PYTHONPATH=Engine python3 -m unittest discover -s ../../.tests/apps/logger
```

Para instalar a partir desta estrutura pelo Manager, use uma versão recompilada com o ManagerBackend.sh atualizado. A versão 0.1.25 original procura os arquivos na raiz.
