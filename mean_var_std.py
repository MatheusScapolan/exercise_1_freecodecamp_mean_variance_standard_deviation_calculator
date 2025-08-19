import numpy as np

def calculate(list):
    """
    Calcula estatísticas (média, variância, desvio padrão, máximo, mínimo e soma)
    para uma matriz 3x3 criada a partir de uma lista de 9 números.

    Parâmetros:
    list (list): Lista contendo exatamente 9 números

    Retorna:
    dict: Dicionário contendo as estatísticas calculadas para:
          - axis 0 (colunas)
          - axis 1 (linhas)
          - matriz achatada (todos os elementos)

    ValueError: Se a lista não contiver exatamente 9 números
    """

    # verifica se a lista contém exatamente 9 elementos
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    # converte a lista em uma matriz NumPy 3x3 e reshape reorganiza os 9 elementos em uma matriz 3x3
    matrix = np.array(list).reshape(3, 3)

    # calcula as estatísticas para cada eixo e para a matriz achatada
    # axis=0: operações ao longo das colunas (resultado: 3 valores)
    # axis=1: operações ao longo das linhas (resultado: 3 valores)
    # axis=None: operações em toda a matriz achatada (resultado: 1 valor)

    calculations = {
        'mean': [
            matrix.mean(axis=0).tolist(),  # média das colunas
            matrix.mean(axis=1).tolist(),  # média das linhas
            float(matrix.mean())           # média de todos os elementos (convertido para float nativo)
        ],
        'variance': [
            matrix.var(axis=0).tolist(),   # variância das colunas
            matrix.var(axis=1).tolist(),   # variância das linhas
            float(matrix.var())            # variância de todos os elementos (convertido para float nativo)
        ],
        'standard deviation': [
            matrix.std(axis=0).tolist(),   # desvio padrão das colunas
            matrix.std(axis=1).tolist(),   # desvio padrão das linhas
            float(matrix.std())            # desvio padrão de todos os elementos (convertido para float nativo)
        ],
        'max': [
            matrix.max(axis=0).tolist(),   # máximo das colunas
            matrix.max(axis=1).tolist(),   # máximo das linhas
            int(matrix.max())              # máximo de todos os elementos (convertido para int nativo)
        ],
        'min': [
            matrix.min(axis=0).tolist(),   # mínimo das colunas
            matrix.min(axis=1).tolist(),   # mínimo das linhas
            int(matrix.min())              # mínimo de todos os elementos (convertido para int nativo)
        ],
        'sum': [
            matrix.sum(axis=0).tolist(),   # soma das colunas
            matrix.sum(axis=1).tolist(),   # soma das linhas
            int(matrix.sum())              # soma de todos os elementos (convertido para int nativo)
        ]
    }

    return calculations