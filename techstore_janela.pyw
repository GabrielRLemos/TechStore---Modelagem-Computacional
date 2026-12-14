"""TechStore com interface gráfica (Tkinter)."""
import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np

TOL = 1e-9
FILIAIS = ["Centro", "Aldeota", "Messejana"]
VENDAS = [[30, 40, 60], [20, 35, 50], [25, 20, 45]]
PRECOS = [2500, 800, 150]
CASOS = {
    "Solução única": [[1, 1, 1, 150], [2, 1, 1, 180], [1, 2, 1, 190]],
    "Infinitas": [[1, 1, 1, 150], [2, 1, 1, 180], [3, 2, 2, 330]],
    "Sem solução": [[1, 1, 1, 150], [2, 1, 1, 180], [3, 2, 2, 350]],
}


def resolver(aumentada):
    """Gauss com pivoteamento parcial. Devolve tipo, solução, posto e matriz escalonada."""
    M = [[float(v) for v in linha] for linha in aumentada]
    r = 0
    for c in range(3):
        if r == 3:
            break
        p = max(range(r, 3), key=lambda i: abs(M[i][c]))
        if abs(M[p][c]) < TOL:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, 3):
            f = M[i][c] / M[r][c]
            M[i] = [a - f * q for a, q in zip(M[i], M[r])]
        r += 1
    if any(abs(linha[3]) > TOL for linha in M[r:]):
        return "Sem solução (sistema inconsistente)", None, r, M
    if r < 3:
        return "Infinitas soluções", None, r, M
    x = [0.0] * 3
    for i in (2, 1, 0):
        x[i] = (M[i][3] - sum(M[i][j] * x[j] for j in range(i + 1, 3))) / M[i][i]
    return "Solução única", x, r, M


def tabela(pai, colunas, linhas):
    t = ttk.Treeview(pai, columns=colunas, show="headings", height=len(linhas))
    for c in colunas:
        t.heading(c, text=c)
        t.column(c, width=130, anchor="center")
    for linha in linhas:
        t.insert("", "end", values=linha)
    t.pack(pady=10)


janela = tk.Tk()
janela.title("TechStore - Modelagem com Álgebra Linear")
janela.geometry("760x560")
estilo = ttk.Style()
estilo.configure(".", font=("Segoe UI", 11))
estilo.configure("Treeview", rowheight=28)
abas = ttk.Notebook(janela)
abas.pack(fill="both", expand=True, padx=8, pady=8)


def nova_aba(nome):
    f = ttk.Frame(abas, padding=12)
    abas.add(f, text=nome)
    return f


# Aba 1: faturamento com gráfico de barras
aba = nova_aba("Faturamento")
totais = [sum(q * p for q, p in zip(l, PRECOS)) for l in VENDAS]
tabela(aba, ["Filial", "Computadores", "Monitores", "Teclados", "Faturamento"],
       [[f, *v, f"R$ {t:,}".replace(",", ".")] for f, v, t in zip(FILIAIS, VENDAS, totais)])
grafico = tk.Canvas(aba, width=640, height=260, bg="white", highlightthickness=0)
grafico.pack()
for i, (filial, total) in enumerate(zip(FILIAIS, totais)):
    x, altura = 80 + i * 190, 200 * total / max(totais)
    grafico.create_rectangle(x, 230 - altura, x + 110, 230, fill="#2f6fdb", width=0)
    grafico.create_text(x + 55, 218 - altura, text=f"R$ {total:,}".replace(",", "."))
    grafico.create_text(x + 55, 245, text=filial)

# Aba 2: sistema editável
aba = nova_aba("Planejamento")
ttk.Label(aba, text="x = computadores, y = monitores, z = teclados").pack()
grade = ttk.Frame(aba)
grade.pack(pady=8)
campos = []
for i in range(3):
    linha = []
    for j, rotulo in enumerate(["x  +", "y  +", "z  =", ""]):
        e = ttk.Entry(grade, width=6, justify="center")
        e.grid(row=i, column=2 * j, pady=3)
        ttk.Label(grade, text=rotulo).grid(row=i, column=2 * j + 1, padx=5)
        linha.append(e)
    campos.append(linha)
botoes = ttk.Frame(aba)
botoes.pack()
resultado = tk.Label(aba, font=("Segoe UI", 14, "bold"), pady=10)
detalhes = tk.Label(aba, font=("Consolas", 11), justify="left")


def calcular():
    try:
        dados = [[float(e.get().replace(",", ".")) for e in l] for l in campos]
    except ValueError:
        messagebox.showerror("Erro", "Preencha todos os campos com números.")
        return
    tipo, x, posto, M = resolver(dados)
    texto = "Matriz escalonada:\n" + "\n".join(
        "  ".join(f"{v + 0:8.2f}" for v in l[:3]) + f"  | {l[3]:8.2f}" for l in M)
    texto += f"\n\nPosto da matriz de coeficientes: {posto}"
    cor = "#b02a2a" if x is None else "#1b7a3a"
    if x:
        tipo += f":  x = {x[0]:.2f}   y = {x[1]:.2f}   z = {x[2]:.2f}"
        np_x = np.linalg.solve([l[:3] for l in dados], [l[3] for l in dados])
        texto += f"\nDiferença para o NumPy: {np.max(np.abs(np_x - x)):.1e}"
    resultado.config(text=tipo, fg=cor)
    detalhes.config(text=texto)


def carregar(nome):
    for linha, valores in zip(campos, CASOS[nome]):
        for e, v in zip(linha, valores):
            e.delete(0, "end")
            e.insert(0, v)
    calcular()


for nome in CASOS:
    ttk.Button(botoes, text=nome, command=lambda n=nome: carregar(n)).pack(side="left", padx=4)
ttk.Button(botoes, text="Calcular", command=calcular).pack(side="left", padx=20)
resultado.pack()
detalhes.pack()
carregar("Solução única")

# Aba 3: preços recuperados
aba = nova_aba("Recuperar preços")
_, precos, _, _ = resolver([[*v, t] for v, t in zip(VENDAS, totais)])
ttk.Label(aba, text=f"det(vendas) = {np.linalg.det(VENDAS):.0f}, diferente de zero: "
                    "a matriz é invertível.").pack(pady=8)
tabela(aba, ["Produto", "Preço recuperado"],
       [[n, f"R$ {p:.2f}"] for n, p in zip(["Computador", "Monitor", "Teclado"], precos)])

# Aba 4: espaço nulo
aba = nova_aba("Mesmo faturamento")
ttk.Label(aba, text="Trocas que não mudam o faturamento (espaço nulo)").pack(pady=8)
tabela(aba, ["Troca", "Computadores", "Monitores", "Teclados", "Efeito"],
       [["A", -8, "+25", 0, "R$ 0"], ["B", -3, 0, "+50", "R$ 0"]])

janela.mainloop()
