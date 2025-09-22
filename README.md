# 🏥 Sprint-3-DASA

Sistema em Python para controle de insumos hospitalares, pensado para facilitar o dia a dia da gestão de itens e medicamentos em ambientes clínicos e hospitalares. Utiliza **estruturas de dados modernas** (fila e pilha) e **algoritmos eficientes de busca e ordenação**, com persistência dos dados em arquivo CSV.

---

## ✨ Funcionalidades Principais

- **Cadastro de itens e medicamentos:** Adicione novos insumos facilmente ao sistema.
- **Remoção de itens:** Remova insumos obsoletos ou indisponíveis do controle.
- **Consumo de insumos:** Registre o uso/baixa de insumos no estoque.
- **Busca de itens:** Localize rapidamente qualquer insumo ou medicamento pelo nome ou código.
- **Ordenação personalizada:** Ordene os itens do estoque por diferentes critérios (nome, quantidade, validade, etc).
- **Geração de relatórios:** Emita relatórios claros e organizados para tomada de decisão e acompanhamento.
- **Uso de arquivo CSV:** Todos os dados são salvos de maneira simples, compatível com Excel e outros softwares.
- **Estruturas de dados:** Implementação de fila e pilha para operações específicas, simulando situações do mundo real, como controle de validade (FIFO) e lote de distribuição (LIFO).

---

## 💡 Como o sistema funciona?

1. **Interface de menus:** Usuário interage com o sistema via terminal, navegando pelos menus claros e intuitivos.
2. **Persistência automática:** Cada alteração é gravada automaticamente no arquivo CSV, garantindo segurança e histórico dos dados.
3. **Estruturas de dados integradas:** Operações de entrada/saída de insumos podem ser feitas usando fila (primeiro que entra, primeiro que sai – controle de validade) ou pilha (controle de lotes recentes).
4. **Relatórios personalizáveis:** Os relatórios permitem análise detalhada do estoque por diferentes filtros, facilitando auditorias e controles internos.

---

## 🚀 Como usar

1. **Clone o repositório:**

2. **Instale o Python 3.x em sua máquina (se ainda não tiver).**

3. **Execute o sistema:**

4. **Siga as instruções exibidas no terminal para cadastrar insumos, registrar consumo, buscar, ordenar e gerar relatórios.**

---

## 📂 Organização dos Arquivos

- `main.py` — Arquivo principal para iniciar o sistema.
- `estoque.csv` — Arquivo onde os insumos são armazenados (gerado automaticamente).
- `utils/` — Funções auxiliares (busca, ordenação, etc.).
- `estruturas/` — Implementações de fila e pilha.

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se livre para abrir issues e pull requests.

---

## 📜 Licença

Este projeto está sob licença MIT.

---

Integrantes
Gabriel Matis Simões  RM556171
Vitor Alves Titus Eskes  RM555137
Nathan Craveiro Gonçalves Amin  RM555508



