# Importa a biblioteca matplotlib, responsável pela criação de gráficos.
# Usamos o módulo pyplot, que fornece funções simples para desenhar gráficos.
import matplotlib.pyplot as plt


# Função responsável por gerar o gráfico de escalonamento (Gantt)
# A agenda é uma lista de tuplas no formato:
# (tarefa, cpu, início, fim)
# Exemplo: ("A", 0, 0, 3)
def grafico_escalonamento(agenda):

    # Cria uma figura (fig) e um conjunto de eixos (ax) para o gráfico.
    fig, ax = plt.subplots()

    # Percorre cada entrada de tarefa na agenda
    # tarefa = nome da tarefa (ex: "A")
    # cpu    = índice do processador (0, 1, 2...)
    # ini    = tempo de início da tarefa
    # fim    = tempo de término da tarefa
    for tarefa, cpu, ini, fim in agenda:

        # Cria uma barra horizontal (gráfico Gantt)
        # - f"CPU{cpu+1}" = rótulo do eixo Y (CPU1, CPU2...)
        # - fim - ini = duração da tarefa no gráfico
        # - left = ponto onde a barra começa (tempo inicial)
        ax.barh(
            f"CPU{cpu+1}",      # Nome do processador (eixo Y)
            fim - ini,          # Largura da barra (duração)
            left=ini,           # Posição inicial no eixo X
            label=tarefa        # Identificação da tarefa
        )

        # Escreve o nome da tarefa dentro da barra no gráfico.
        # ini + (fim - ini)/2 → calcula o centro da barra no tempo
        # cpu → posição vertical correspondente ao processador
        ax.text(
            ini + (fim - ini) / 2,
            cpu + 0.05,         # leve deslocamento para centralizar visualmente
            tarefa,
            va='center',        # alinhamento vertical centralizado
            ha='center',        # alinhamento horizontal centralizado
            color='white'       # texto branco para melhor contraste
        )

    # Rótulo do eixo X
    ax.set_xlabel("Tempo")

    # Rótulo do eixo Y
    ax.set_ylabel("Processadores")

    # Título principal do gráfico
    ax.set_title("Gráfico de Escalonamento (Gantt)")

    # Mostra o gráfico na tela
    plt.show()
