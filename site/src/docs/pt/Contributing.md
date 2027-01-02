[Início](/Qlab-Scripts/pt/docs/Home/) › [Sumário](/Qlab-Scripts/pt/) › Desenvolvimento

# 🤝 Contribuir com o QLab Advanced Scripts

Um erro reprodutível, um preset útil ou um exemplo mais claro é uma boa primeira contribuição. [Open an issue](https://github.com/antoniondc/Qlab-Scripts/issues/new) com o nome do script, versões, seleção, passos, resultado esperado e comportamento real. Remova dados de apresentação privados.

## Testar um garfo

1. [Fork the repository](https://github.com/antoniondc/Qlab-Scripts/fork). Clone seu garfo, crie um branch e mude um comportamento.

```sh
git clone https://github.com/YOUR-USERNAME/Qlab-Scripts.git
cd Qlab-Scripts
git switch -c recall/master-minus-three
```

2. Siga [Creating a Recall](/Qlab-Scripts/pt/docs/Creating-a-Recall/) ou [First script](/Qlab-Scripts/pt/docs/First-Script/). Na escolha Manager **Local Folder** para testar as alterações não comprometidas. Para um ramo publicado, escolha GitHub, digite o seu URL do garfo, atualize e selecione o branch.
3. Review `git diff` e `git status`. Stage somente seus arquivos pretendidos. Persista e empurre seu branch para o garfo.
4. [Open a pull request](https://github.com/antoniondc/Qlab-Scripts/compare) contra o projeto. Inclua a mudança de comportamento, majors afetados, dependências, [tests](/Qlab-Scripts/pt/docs/Testing/), riscos e alterações de documentação.

O wiki tem um histórico Git separado. Siga o [documentation checklist](/Qlab-Scripts/pt/docs/Documentation/) para imagens e exemplos. Anexe o Markdown proposto ou ligue um problema de documentação do código PR. Preservar a atribuição original e seguir o [coding standards](/Qlab-Scripts/pt/docs/Coding-Standards/).
