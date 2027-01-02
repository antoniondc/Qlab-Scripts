[Início](/Qlab-Scripts/pt/docs/Home/) › [Sumário](/Qlab-Scripts/pt/) › Desenvolvimento

# 🧪 Testes antes da implantação

Use um duplicado salvo, mídia copiada e saídas isoladas. Grave macOS, QLab maior e compila, versão Utilities, revisão de código fonte e método de invocação.

| Ensaio | Provas esperadas |
|---|---|
| Compilar de uma fonte limpa | Os arquivos pretendidos aparecem no plano. Sem falhas de dependência ocultas |
| Seleção vazia, única, múltipla e mista | Casos suportados produzem a contagem documentada. Casos inválidos deixam as cues intocado |
| Cancelar cada diálogo | Sem edições não intencionadas ou reprodução |
| Mudar o foco com dois projetos abertos | A operação fica com o workspace capturado ou pára com segurança |
| Edit Mode e Show Mode | Os resultados correspondem à política preset |
| Ativar um Recall pelo teclado | A lista selecionada e o alvo pretendido mantêm-se em foco. Verifique se existem atalhos que também mudem de lista |
| Corre duas vezes. | Repetições, comutações ou faltas conforme documentado |
| Salvar, reabrir e inspecionar | Alvos, notas, patches e gatilhos permanecem válidos |
| Atualizar um Recall personalizado | Proteger e Ignorar comporte-se como documentado. Verifique a fonte anterior no backup |

Para cada major suportado, registre **passed**, **failed** ou **not tested** separadamente. Uma compilação bem- sucedida sozinha é insuficiente para uma etiqueta estável.

[Build checks](/Qlab-Scripts/pt/docs/Building/) · [Report results](/Qlab-Scripts/pt/docs/Contributing/)
