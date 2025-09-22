# 📊 Relatório Técnico — Uso de Estruturas e Algoritmos no Sprint-3-DASA

Este relatório explica **como cada estrutura de dados e algoritmo** foi aplicado no sistema para controle de insumos hospitalares, detalhando o papel de cada componente no contexto do problema.

---

## 1. Fila (`fila.py`)
**Conceito:** Fila (FIFO — First In, First Out)

**Aplicação no Projeto:**
- **Finalidade:** Gerenciar insumos de acordo com o princípio de quem chega primeiro sai primeiro, ideal para controle de validade de medicamentos e materiais perecíveis.
- **Funções principais:**
  - `enfileirar(item)`: insere novo item no final da fila (novo estoque chegando).
  - `desenfileirar()`: remove o primeiro item (item mais antigo consumido primeiro).
  - Usado para simular o uso/hospitalar real, onde o material mais antigo deve ser consumido antes.

---

## 2. Pilha (`pilha.py`)
**Conceito:** Pilha (LIFO — Last In, First Out)

**Aplicação no Projeto:**
- **Finalidade:** Gerenciar cenários onde o último lote inserido é o primeiro a ser utilizado, comum em abastecimento rápido ou emergencial.
- **Funções principais:**
  - `empilhar(item)`: adiciona item ao topo da pilha (novo lote).
  - `desempilhar()`: remove o item mais recente (último lote sendo usado prioritariamente).
  - Útil para simular situações de uso emergencial, retorno de insumos ao estoque ou controle de lotes específicos.

---

## 3. Algoritmos de Busca (`busca.py`)
**a) Busca Sequencial**
- **Como funciona:** Percorre toda a lista de insumos procurando o item pelo nome.
- **Quando usar:** Quando a lista não está ordenada ou para pequenas quantidades de dados.

**b) Busca Binária**
- **Como funciona:** Procura o item na lista ordenada, dividindo o espaço de busca a cada tentativa.
- **Quando usar:** Quando a lista de insumos está ordenada por nome. Permite localizar rapidamente insumos grandes volumes.

---

## 4. Algoritmos de Ordenação (`ordenacao.py`)
**a) Merge Sort**
- **Como funciona:** Algoritmo de ordenação estável e eficiente para grandes volumes de dados. Divide a lista e reagrupa ordenando.
- **Uso no projeto:** Para organizar insumos por diferentes critérios (quantidade, validade, nome) antes de relatórios ou buscas binárias.

**b) Quick Sort**
- **Como funciona:** Algoritmo rápido, particiona a lista em torno de um pivô e ordena os subconjuntos recursivamente.
- **Uso no projeto:** Alternativa eficiente ao merge sort para ordenação dos insumos, permitindo operações mais ágeis em grandes estoques.

---

## 5. Contexto Integrado
- **CSV:** Todos os dados são persistentes, simulando um estoque real e garantindo que as movimentações (entrada e saída) mantenham consistência histórica.
- **Menus e interação:** Estruturas e algoritmos são integrados no menu principal (via `main.py`), permitindo a escolha do método conforme a demanda da rotina hospitalar.

---

## 6. Exemplo de Fluxo
1. **Cadastro:** Item entra na fila (controle por validade).
2. **Consumo:** Item antigo removido via `desenfileirar` ou, em emergências, via `desempilhar`.
3. **Relatórios/Busca:** Algoritmos organizam os dados e permitem buscas rápidas, facilitando auditoria e gestão eficiente.

---

**Resumo:**  
O Sprint-3-DASA utiliza conceitos fundamentais de estrutura de dados e algoritmos clássicos, aplicando-os de maneira prática para resolver os desafios do controle de insumos hospitalares, otimizando tanto o desempenho quanto a segurança da informação em saúde.
