# ================================================================
#  CLASSE GRAFO
#  Representa um Grafo Direcionado para modelar dependências
#  entre tarefas, incluindo:
#    - Lista de adjacência
#    - Duração de tarefas
#    - BFS e DFS
#    - Detecção de ciclo
#    - Ordenação topológica
#    - Cálculo do caminho crítico (CPM)
#    - Escalonamento com múltiplos processadores
# ================================================================

class Grafo:

    # ------------------------------------------------------------
    # Construtor do Grafo
    # ------------------------------------------------------------
    def __init__(self):
        # Lista de adjacência:
        # Cada vértice aponta para uma lista de tuplas (vizinho, peso)
        self.adjacentes = {}

        # Guarda a duração das tarefas
        # Exemplo: {"A": 3, "B": 2}
        self.duracoes = {}

    # ------------------------------------------------------------
    # Adiciona um vértice ao grafo
    # ------------------------------------------------------------
    def adicionar_vertice(self, v):
        # Só adiciona se ainda não existe
        if v not in self.adjacentes:
            self.adjacentes[v] = []

    # ------------------------------------------------------------
    # Adiciona uma aresta direcionada ORIGEM → DESTINO
    # ------------------------------------------------------------
    def adicionar_aresta(self, origem, destino, peso=1):
        # Garante que os vértices existem
        self.adicionar_vertice(origem)
        self.adicionar_vertice(destino)

        # Conecta origem → destino
        self.adjacentes[origem].append((destino, peso))

    # ------------------------------------------------------------
    # Mostra o grafo em formato de lista de adjacência
    # ------------------------------------------------------------
    def mostrar(self):
        print("Grafo (lista de adjacência):")
        for vertice in self.adjacentes:
            print(f"{vertice} -> {self.adjacentes[vertice]}")

    # ============================================================
    # DETECÇÃO DE CICLO (Importante para garantir DAG)
    # ============================================================
    def tem_ciclo(self):
        # 0 = não visitado
        # 1 = visitando (pilha recursiva)
        # 2 = finalizado
        visitado = {v: 0 for v in self.adjacentes}

        # DFS para detectar ciclo
        def dfs(v):
            if visitado[v] == 1:
                return True  # ciclo encontrado
            if visitado[v] == 2:
                return False

            visitado[v] = 1  # marcando como visitando

            for (vizinho, _) in self.adjacentes[v]:
                if dfs(vizinho):
                    return True

            visitado[v] = 2  # finalizado
            return False

        # Testa todos os vértices
        for v in self.adjacentes:
            if visitado[v] == 0:
                if dfs(v):
                    return True

        return False

    # ============================================================
    # BUSCA EM PROFUNDIDADE (DFS)
    # ============================================================
    def busca_dfs(self, inicio):
        visitados = set()
        resultado = []

        def dfs(v):
            visitados.add(v)
            resultado.append(v)

            # Percorre vizinhos
            for (vizinho, _) in self.adjacentes[v]:
                if vizinho not in visitados:
                    dfs(vizinho)

        if inicio in self.adjacentes:
            dfs(inicio)
        else:
            print(f"Vértice {inicio} não existe no grafo.")

        return resultado

    # ============================================================
    # BUSCA EM LARGURA (BFS)
    # ============================================================
    def busca_bfs(self, inicio):
        if inicio not in self.adjacentes:
            print(f"Vértice {inicio} não existe no grafo.")
            return []

        visitados = set([inicio])
        fila = [inicio]
        resultado = []

        while fila:
            atual = fila.pop(0)
            resultado.append(atual)

            # Adiciona vizinhos
            for (vizinho, _) in self.adjacentes[atual]:
                if vizinho not in visitados:
                    visitados.add(vizinho)
                    fila.append(vizinho)

        return resultado

    # ============================================================
    # ORDENAÇÃO TOPOLÓGICA — Algoritmo de Kahn
    # ============================================================
    def ordenacao_topologica(self):
        # Grau de entrada (quantas dependências cada tarefa tem)
        grau_entrada = {v: 0 for v in self.adjacentes}

        # Conta entradas de cada vértice
        for v in self.adjacentes:
            for (vizinho, _) in self.adjacentes[v]:
                grau_entrada[vizinho] += 1

        # Lista de tarefas sem dependências
        fila = [v for v in grau_entrada if grau_entrada[v] == 0]
        ordem = []

        while fila:
            atual = fila.pop(0)
            ordem.append(atual)

            # Remove dependências para vizinhos
            for (vizinho, _) in self.adjacentes[atual]:
                grau_entrada[vizinho] -= 1
                if grau_entrada[vizinho] == 0:
                    fila.append(vizinho)

        if len(ordem) != len(self.adjacentes):
            raise Exception("O grafo possui ciclo; não é possível ordenar.")

        return ordem

    # ============================================================
    # CAMINHO CRÍTICO (CPM)
    # ============================================================
    def caminho_critico(self):
        ordem = self.ordenacao_topologica()

        # EARLY START (ES) e EARLY FINISH (EF)
        ES = {v: 0 for v in self.adjacentes}
        EF = {v: 0 for v in self.adjacentes}

        # Calcula ES e EF
        for v in ordem:
            dur = self.duracoes.get(v, 0)
            EF[v] = ES[v] + dur

            for (vizinho, _) in self.adjacentes[v]:
                ES[vizinho] = max(ES[vizinho], EF[v])

        duracao_total = max(EF.values())

        # LATE FINISH (LF) e LATE START (LS)
        LF = {v: duracao_total for v in self.adjacentes}
        LS = {v: 0 for v in self.adjacentes}

        for v in reversed(ordem):
            dur = self.duracoes.get(v, 0)

            if not self.adjacentes[v]:  # se não há sucessores
                LF[v] = duracao_total
            else:
                LF[v] = min(LS[vizinho] for (vizinho, _) in self.adjacentes[v])

            LS[v] = LF[v] - dur

        # FOLGA = LS - ES
        folga = {v: LS[v] - ES[v] for v in self.adjacentes}

        # Caminho crítico = tarefas sem folga
        caminho_critico = [v for v in ordem if folga[v] == 0]

        return ES, LS, folga, caminho_critico, duracao_total

    # ============================================================
    # Define a duração de uma tarefa
    # ============================================================
    def definir_duracao(self, vertice, duracao):
        self.adicionar_vertice(vertice)
        self.duracoes[vertice] = duracao

    # ============================================================
    # ESCALONAMENTO EM MÚLTIPLOS PROCESSADORES
    # ============================================================
    def escalonar(self, num_processadores):

        # ---------------------------------------------------------
        # Calcula grau de entrada (dependências)
        # ---------------------------------------------------------
        grau_entrada = {v: 0 for v in self.adjacentes}
        for v in self.adjacentes:
            for (vizinho, _) in self.adjacentes[v]:
                grau_entrada[vizinho] += 1

        # Tarefas prontas para rodar
        prontas = [v for v in grau_entrada if grau_entrada[v] == 0]

        # Estado dos CPUs:
        # processadores[i] = (tarefa, termina_em)
        processadores = [None] * num_processadores
        tempo = 0
        agenda = []  # registro final da simulação

        # Função auxiliar: avança tempo até o próximo término
        def avancar_tempo():
            ativos = [p for p in processadores if p is not None]
            return min(p[1] for p in ativos)

        # ---------------------------------------------------------
        # LOOP PRINCIPAL DO ESCALONAMENTO
        # ---------------------------------------------------------
        while prontas or any(p is not None for p in processadores):

            # Atribuir tarefas disponíveis a processadores livres
            for i in range(num_processadores):
                if processadores[i] is None and prontas:
                    tarefa = prontas.pop(0)
                    dur = self.duracoes.get(tarefa, 1)

                    processadores[i] = (tarefa, tempo + dur)
                    agenda.append((tarefa, i, tempo, tempo + dur))

            # Avançar no tempo
            tempo = avancar_tempo()

            # Processar finalizações
            for i in range(num_processadores):
                p = processadores[i]
                if p is not None and p[1] == tempo:
                    tarefa_finalizada = p[0]
                    processadores[i] = None  # libera CPU

                    # Reduz dependências
                    for (vizinho, _) in self.adjacentes[tarefa_finalizada]:
                        grau_entrada[vizinho] -= 1
                        if grau_entrada[vizinho] == 0:
                            prontas.append(vizinho)

        return agenda, tempo
