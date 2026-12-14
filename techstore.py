"""TechStore: modelagem computacional com sistemas lineares."""
import numpy as np

TOL = 1e-9
PRODUTOS = ["Computadores", "Monitores", "Teclados"]
FILIAIS = ["Centro", "Aldeota", "Messejana"]
VENDAS = [[30, 40, 60], [20, 35, 50], [25, 20, 45]]
PRECOS = [2500, 800, 150]


def escalonar(A, b, pivotear=True):
    """Eliminação de Gauss. Devolve a matriz aumentada escalonada e as colunas com pivô."""
    M = [[float(v) for v in linha] + [float(t)] for linha, t in zip(A, b)]
    linhas, colunas = len(M), len(M[0]) - 1
    pivos, r = [], 0
    for c in range(colunas):
        if r == linhas:
            break
        # Pivoteamento parcial: usa o maior valor da coluna para reduzir erros
        if pivotear:
            p = max(range(r, linhas), key=lambda i: abs(M[i][c]))
        else:
            p = next((i for i in range(r, linhas) if M[i][c] != 0), r)
        if M[p][c] == 0 or (pivotear and abs(M[p][c]) < TOL):
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, linhas):
            f = M[i][c] / M[r][c]
            M[i] = [a - f * q for a, q in zip(M[i], M[r])]
        pivos.append(c)
        r += 1
    return M, pivos


def resolver(A, b, pivotear=True):
    """Classifica o sistema pelo posto e, se a solução for única, calcula x."""
    M, pivos = escalonar(A, b, pivotear)
    n, posto = len(A[0]), len(pivos)
    if any(abs(linha[-1]) > TOL for linha in M[posto:]):
        return "inconsistente (sem solução)", None, posto
    if posto < n:
        return "possível e indeterminado (infinitas soluções)", None, posto
    x = [0.0] * n
    for i in range(n - 1, -1, -1):  # substituição regressiva
        soma = sum(M[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (M[i][-1] - soma) / M[i][i]
    return "possível e determinado (solução única)", x, posto


def mostrar(titulo, A, b):
    tipo, x, posto = resolver(A, b)
    print(f"\n--- {titulo} ---")
    for linha, t in zip(A, b):
        print("  ", linha, "=", t)
    print(f"Posto de A: {posto} | Sistema {tipo}")
    if x:
        for nome, valor in zip(PRODUTOS, x):
            print(f"  {nome}: {valor:.2f}")


def main():
    print("=== 1. Faturamento (matriz x vetor) ===")
    faturamento = [sum(q * p for q, p in zip(linha, PRECOS)) for linha in VENDAS]
    for filial, total in zip(FILIAIS, faturamento):
        print(f"  {filial}: R$ {total:,.2f}")

    print("\n=== 2. Planejamento de demanda: três casos ===")
    # Relações do planejamento comercial da TechStore
    mostrar("Solução única", [[1, 1, 1], [2, 1, 1], [1, 2, 1]], [150, 180, 190])
    # A terceira equação é a soma das duas primeiras (informação repetida)
    mostrar("Infinitas soluções", [[1, 1, 1], [2, 1, 1], [3, 2, 2]], [150, 180, 330])
    # Mesma equação, com um total que contradiz as anteriores
    mostrar("Sem solução", [[1, 1, 1], [2, 1, 1], [3, 2, 2]], [150, 180, 350])

    print("\n=== 3. Recuperar os preços a partir do faturamento ===")
    print(f"det(vendas) = {np.linalg.det(VENDAS):.0f} (diferente de 0: há solução única)")
    mostrar("Preços desconhecidos", VENDAS, faturamento)

    print("\n=== 4. Comparação com o NumPy ===")
    _, x, _ = resolver(VENDAS, faturamento)
    x_np = np.linalg.solve(VENDAS, faturamento)
    print("  Nosso: ", x)
    print("  NumPy: ", x_np.tolist())
    print("  Maior diferença:", np.max(np.abs(np.array(x) - x_np)))

    print("\n=== 5. Erros de arredondamento ===")
    A, b = [[1e-20, 1], [1, 1]], [1, 2]  # resposta correta: aproximadamente [1, 1]
    # sem pivoteamento, a conta direta perde o valor de x
    M, _ = escalonar(A, b, pivotear=False)
    y = M[1][2] / M[1][1]
    x1 = (M[0][2] - M[0][1] * y) / M[0][0]
    print("  Sem pivoteamento:", [x1, y])
    print("  Com pivoteamento:", np.linalg.solve(A, b).tolist(), "(NumPy)")
    M, _ = escalonar([[1, 1], [1e-20, 1]], [2, 1])
    y = M[1][2] / M[1][1]
    print("  Com pivoteamento:", [M[0][2] - y, y], "(nosso, linhas trocadas)")


if __name__ == "__main__":
    main()
