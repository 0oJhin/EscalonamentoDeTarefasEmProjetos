# Importa a classe Grafo que contém toda a lógica de grafos
from grafo import Grafo

# Importa a função responsável por gerar o gráfico de Gantt
from grafico import grafico_escalonamento  

# ============================
# FUNÇÃO PARA DESENHAR O GRAFO
# ============================
import networkx as nx
import matplotlib.pyplot as plt

def desenhar_grafo(grafo):
    G = nx.DiGraph()

    # Adiciona vértices e arestas no grafo visual
    for v in grafo.adjacentes:
        for (vizinho, peso) in grafo.adjacentes[v]:
            G.add_edge(v, vizinho, weight=peso)

    # Layout automático
    pos = nx.spring_layout(G, seed=42)

    # Desenha os nós
    nx.draw(
        G, pos,
        with_labels=True,
        node_size=2000,
        node_color="lightblue",
        arrows=True,
        font_size=12
    )

    # Desenha os pesos nas arestas
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    plt.title("Representação Gráfica do Grafo (DAG)")
    plt.show()


def main():

    # ==========================================================
    # 1. CRIAÇÃO DO GRAFO E MODELAGEM DAS DEPENDÊNCIAS
    # ==========================================================
    g = Grafo()

    # Adiciona dependências entre tarefas
    g.adicionar_aresta("A", "B")
    g.adicionar_aresta("A", "C")
    g.adicionar_aresta("B", "D")

    # Mostra a estrutura do grafo
    g.mostrar()

    # ==========================================================
    # EXTRA: GERA E EXIBE A IMAGEM DO GRAFO
    # ==========================================================
    print("\nGerando imagem do grafo...")
    desenhar_grafo(g)
    
    # ==========================================================
    # 2. DETECÇÃO DE CICLO
    # ==========================================================
    if g.tem_ciclo():
        print("O grafo TEM ciclo (não é um DAG)")
    else:
        print("O grafo NÃO tem ciclo (é um DAG)")
    
    # ==========================================================
    # 3. ORDENAÇÃO TOPOLÓGICA
    # ==========================================================
    print("Ordenação Topológica:", g.ordenacao_topologica())

    
    # 4. DEFINIÇÃO DAS DURAÇÕES DAS TAREFAS
    
    g.definir_duracao("A", 3)
    g.definir_duracao("B", 2)
    g.definir_duracao("C", 4)
    g.definir_duracao("D", 5)
    g.definir_duracao("E", 3)
    g.definir_duracao("F", 3)
    g.definir_duracao("G", 2)
    g.definir_duracao("H", 4)
    g.definir_duracao("I", 5)
    g.definir_duracao("J", 4)
    g.definir_duracao("K", 3)
    g.definir_duracao("L", 2)
    g.definir_duracao("M", 4)
    g.definir_duracao("N", 5)
    g.definir_duracao("O", 3)
    g.definir_duracao("P", 3)
    g.definir_duracao("Q", 2)
    g.definir_duracao("R", 4)
    g.definir_duracao("S", 5)
    g.definir_duracao("T", 4)
    g.definir_duracao("U", 3)

    # ==========================================================
    # 5. CÁLCULO DO CAMINHO CRÍTICO (CPM)
    # ==========================================================
    ES, LS, folga, critico, duracao_total = g.caminho_critico()

    print("Early Start:", ES)
    print("Late Start:", LS)
    print("Folgas:", folga)
    print("Caminho Crítico:", critico)
    print("Duração total do projeto:", duracao_total)

    # ==========================================================
    # 6. BUSCAS DFS E BFS
    # ==========================================================
    print("DFS a partir de A:", g.busca_dfs("A"))
    print("BFS a partir de A:", g.busca_bfs("A"))

    # ==========================================================
    # 7. SIMULAÇÃO DE ESCALONAMENTO EM PROCESSADORES
    # ==========================================================
    num_proc = int(input("Digite o número de processadores: "))

    agenda, tempo_total = g.escalonar(num_proc)

    print("\n=== ESCALONAMENTO FINAL ===")
    for tarefa, cpu, ini, fim in agenda:
        print(f"CPU{cpu+1}: {tarefa} ({ini}–{fim})")

    print("\nTempo total de execução:", tempo_total)
    
    # ==========================================================
    # 8. GERAÇÃO DO GRÁFICO DE GANTT DO ESCALONAMENTO
    # ==========================================================
    grafico_escalonamento(agenda)


# Garante que o programa só execute se este arquivo for rodado diretamente
if __name__ == "__main__":
    main()
