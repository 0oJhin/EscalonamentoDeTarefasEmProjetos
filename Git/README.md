📘 Projeto: Simulação de Escalonamento de Tarefas Usando Teoria dos Grafos
🎯 Objetivo do Projeto

Este projeto aplica conceitos da Teoria dos Grafos na modelagem e simulação do escalonamento de tarefas.
Inclui:

Representação do problema como um DAG (grafo direcionado acíclico)

Execução de BFS e DFS

Detecção de ciclos

Ordenação topológica

Cálculo completo do Caminho Crítico (CPM)

Simulação de tarefas em múltiplos processadores

Geração de um Gráfico de Gantt com Matplotlib

🧩 Estrutura do Projeto
projeto_grafos/
│
├── src/
│   ├── grafo.py        # Classe Grafo e todos os algoritmos
│   ├── grafico.py      # Geração do gráfico de Gantt
│   ├── main.py         # Execução principal do programa
│
└── README.md

🏗️ Modelagem por Grafos
✔ Tipo de Grafo:

Direcionado

Ponderado (duração das tarefas)

Acíclico (DAG)

✔ Representação:

Lista de adjacência (dicionário de listas)

✔ Interpretação:

Cada vértice é uma tarefa

Cada aresta representa uma dependência

Peso da aresta = duração da tarefa anterior

Exemplo:

A → B  significa que B só inicia após A terminar.

🧠 Algoritmos Implementados
🔹 BFS – Busca em Largura

Percorre o grafo por níveis.

🔹 DFS – Busca em Profundidade

Usado também para detecção de ciclos.

🔹 Detecção de Ciclo

Garantia de que o grafo é um DAG.

🔹 Ordenação Topológica

Usando o algoritmo de Kahn.

🔹 CPM – Caminho Crítico

Cálculo de:

ES – Early Start

LS – Late Start

Folga (Slack)

Caminho crítico completo

Duração total do projeto

🔹 Escalonamento com Múltiplos Processadores

Simula execução paralela considerando:

dependências

durações

ordem topológica

CPUs disponíveis

🔹 Gráfico de Gantt

Exibe visualmente o escalonamento gerado.

▶️ Como Executar o Projeto
1. Instalar dependências:
pip install matplotlib

2. Executar o programa:
python src/main.py

3. Informar o número de processadores:

Exemplo:

Digite o número de processadores: 2

📊 Exemplo de Saída
Escalonamento:
CPU1: A (0–3)
CPU1: B (3–5)
CPU2: C (3–7)
CPU1: D (5–10)

Tempo total: 10
Caminho Crítico: A → B → D

Gráfico de Gantt:

Um gráfico será exibido mostrando cada CPU e as tarefas executadas.

✔ Resultados do Projeto

Grafo corretamente modelado como DAG

Ordenação topológica funcionando

Caminho crítico calculado corretamente

Escalonamento distribuído entre CPUs

Visualização gráfica clara e profissional

Código modular, comentado e de fácil leitura

🏁 Conclusão

O projeto cumpre todos os requisitos da disciplina:

Aplicação de teoria dos grafos

Execução de algoritmos clássicos

Modelagem realista do problema

Simulação completa de escalonamento

Geração de visualização gráfica

Análise de caminho crítico e tempo total

Este trabalho demonstra domínio prático dos conceitos estudados, integrando teoria, implementação e visualização.