# TechStore: Álgebra Linear na prática

A TechStore é uma empresa fictícia com três filiais em Fortaleza. Ela vende computadores, monitores e teclados. Usamos **modelagem computacional**: transformamos o problema da empresa em matemática e deixamos o computador calcular.

## 1. Matrizes: quanto cada filial faturou?

Cada linha é uma filial e cada coluna é um produto. Multiplicando a matriz de vendas (**V**) pelo vetor de preços (**P**), saem os faturamentos (**F**): cada filial fatura a soma das quantidades vendidas vezes o preço de cada produto.

| Filial | Computadores (R$ 2.500) | Monitores (R$ 800) | Teclados (R$ 150) | Faturamento |
|---|---:|---:|---:|---:|
| Centro | 30 | 40 | 60 | R$ 116.000 |
| Aldeota | 20 | 35 | 50 | R$ 85.500 |
| Messejana | 25 | 20 | 45 | R$ 85.250 |

Exemplo do Centro: 30×2500 + 40×800 + 60×150 = **R$ 116.000**.

Na janela do programa, a aba **Faturamento** mostra essa tabela junto com um gráfico de barras comparando as três filiais.

## 2. Sistemas lineares: quantos produtos disponibilizar?

Agora o problema é o contrário: dadas as relações entre as quantidades, descobrir quantos produtos satisfazem todas ao mesmo tempo. Chamando `x` = computadores, `y` = monitores e `z` = teclados (as relações abaixo são hipóteses do exemplo):

```
x  + y  + z = 150
2x + y  + z = 180
x  + 2y + z = 190
```

### Eliminação de Gauss

A ideia é combinar as equações para eliminar incógnitas, até sobrar uma equação com uma incógnita só:

| Passo | Operação | Resultado |
|---|---|---|
| 1 | L2 − 2·L1 | −y − z = −120 |
| 2 | L3 − L1 | y = 40 |
| 3 | nova L3 + nova L2 | −z = −80 |

Então `y = 40`, `z = 80` e `x = 150 − 40 − 80 = 30`. Ou seja: **30 computadores, 40 monitores e 80 teclados**.

### Os três tipos de solução

O **posto** é a quantidade de equações que trazem informação independente. Comparando o posto com o número de incógnitas, dá para classificar o sistema. Mudando só a terceira equação do exemplo, aparecem os três casos:

| Caso | 3ª equação | Posto | O que significa |
|---|---|---:|---|
| Única | x + 2y + z = 190 | 3 | Há exatamente uma resposta |
| Infinitas | 3x + 2y + 2z = 330 | 2 | A 3ª repete as outras (é a soma das duas primeiras) |
| Nenhuma | 3x + 2y + 2z = 350 | 2 | A 3ª contradiz as outras (mesmos coeficientes, total incompatível) |

No caso de infinitas soluções, sobra um grau de liberdade: das duas primeiras equações sai `x = 30` e `y + z = 120`, e qualquer par `(y, z)` com essa soma funciona.

Na aba **Planejamento** da janela dá para escolher um dos três casos com um clique ou digitar os próprios coeficientes e clicar em **Calcular**. O programa mostra o tipo de solução, a matriz escalonada, o posto e, quando a solução é única, os valores de `x`, `y` e `z` conferidos com o NumPy.

## 3. Determinante e inversa: e se os preços sumirem?

Se conhecemos as vendas (**V**) e os faturamentos (**F**), os preços podem ser recuperados resolvendo **V·P = F**, ou seja, **P = V⁻¹F**. Isso só funciona se a matriz de vendas for invertível, o que acontece quando o determinante é diferente de zero.

Aqui, **det(V) = 2750 ≠ 0**, então o sistema tem solução única e recuperamos exatamente os preços originais: **R$ 2.500, R$ 800 e R$ 150**. É o que a aba **Recuperar preços** mostra.

## 4. Espaço nulo: trocas que não mudam o faturamento

Quais mudanças nas quantidades vendidas mantêm o faturamento exatamente igual? Procuramos mudanças `(a, b, c)` tais que:

```
2500a + 800b + 150c = 0
```

Esse conjunto de mudanças é o **espaço nulo** (núcleo) da linha de preços. Duas trocas independentes que funcionam:

- **Troca A:** 8 computadores a menos e 25 monitores a mais → −8×2500 + 25×800 = R$ 0
- **Troca B:** 3 computadores a menos e 50 teclados a mais → −3×2500 + 50×150 = R$ 0

Qualquer combinação dessas duas trocas também mantém o faturamento. É o conteúdo da aba **Mesmo faturamento**.

> Manter o faturamento não significa manter o lucro nem a demanda: os custos e o interesse dos clientes por cada produto são diferentes. O espaço nulo mostra o que a matemática permite, não o que a empresa deve fazer.

## 5. Arredondamento e pivoteamento

O computador guarda números com precisão limitada, e isso pode quebrar a eliminação de Gauss se as equações forem usadas na ordem errada. Exemplo clássico:

```
10⁻²⁰x + y = 1
x + y = 2
```

A resposta correta é aproximadamente `x = 1`, `y = 1`. Sem trocar as linhas, o programa usa a primeira equação como pivô, o coeficiente minúsculo `10⁻²⁰` faz o cálculo perder o `x` no arredondamento e o resultado sai `x = 0`, errado. Com **pivoteamento parcial** — usar primeiro a linha de maior coeficiente na coluna — o resultado sai correto.

Por isso a função `resolver` do programa sempre escolhe, a cada coluna, a linha com o maior valor absoluto como pivô antes de eliminar as outras.

## O programa

| Arquivo | Para que serve |
|---|---|
| `techstore.py` | Mostra todos os cálculos no terminal, inclusive a comparação com o NumPy e o exemplo de arredondamento |
| `techstore_janela.pyw` | Versão com janela, abas e botões (Tkinter) |

### Como usar

1. Instale o Python.
2. Rode `pip install numpy` uma vez.
3. Para a versão com janela, dê dois cliques em `techstore_janela.pyw` (a extensão `.pyw` abre só a janela, sem console, no Windows). Para a versão de terminal, rode `python techstore.py`.

### Abas da janela

- **Faturamento:** tabela de vendas e faturamento por filial, com gráfico de barras.
- **Planejamento:** escolha um dos três casos de sistema linear ou digite seus números e clique em **Calcular**.
- **Recuperar preços:** mostra o determinante da matriz de vendas e os preços recuperados.
- **Mesmo faturamento:** as trocas do espaço nulo que não alteram o faturamento.

### Por dentro

A função `resolver` é o núcleo do programa: ela recebe a matriz aumentada do sistema, faz a eliminação de Gauss com pivoteamento parcial, conta o posto, identifica o tipo de solução (única, infinitas ou nenhuma) e, quando a solução é única, calcula `x`, `y` e `z` de baixo para cima, por substituição regressiva. Os dados do problema (filiais, vendas, preços e os três casos) ficam em constantes no topo do arquivo, e a interface é montada com Tkinter/ttk.
# TechStore: Álgebra Linear na prática

A TechStore é uma empresa fictícia com três filiais em Fortaleza. Ela vende computadores, monitores e teclados. Usamos **modelagem computacional**: transformamos o problema da empresa em matemática e deixamos o computador calcular.

## 1. Matrizes: quanto cada filial faturou?

Cada linha é uma filial e cada coluna é um produto. Multiplicando a matriz de vendas (**V**) pelo vetor de preços (**P**), saem os faturamentos (**F**): cada filial fatura a soma das quantidades vendidas vezes o preço de cada produto.

| Filial | Computadores (R$ 2.500) | Monitores (R$ 800) | Teclados (R$ 150) | Faturamento |
|---|---:|---:|---:|---:|
| Centro | 30 | 40 | 60 | R$ 116.000 |
| Aldeota | 20 | 35 | 50 | R$ 85.500 |
| Messejana | 25 | 20 | 45 | R$ 85.250 |

Exemplo do Centro: 30×2500 + 40×800 + 60×150 = **R$ 116.000**.

Na janela do programa, a aba **Faturamento** mostra essa tabela junto com um gráfico de barras comparando as três filiais.

## 2. Sistemas lineares: quantos produtos disponibilizar?

Agora o problema é o contrário: dadas as relações entre as quantidades, descobrir quantos produtos satisfazem todas ao mesmo tempo. Chamando `x` = computadores, `y` = monitores e `z` = teclados (as relações abaixo são hipóteses do exemplo):

```
x  + y  + z = 150
2x + y  + z = 180
x  + 2y + z = 190
```

### Eliminação de Gauss

A ideia é combinar as equações para eliminar incógnitas, até sobrar uma equação com uma incógnita só:

| Passo | Operação | Resultado |
|---|---|---|
| 1 | L2 − 2·L1 | −y − z = −120 |
| 2 | L3 − L1 | y = 40 |
| 3 | nova L3 + nova L2 | −z = −80 |

Então `y = 40`, `z = 80` e `x = 150 − 40 − 80 = 30`. Ou seja: **30 computadores, 40 monitores e 80 teclados**.

### Os três tipos de solução

O **posto** é a quantidade de equações que trazem informação independente. Comparando o posto com o número de incógnitas, dá para classificar o sistema. Mudando só a terceira equação do exemplo, aparecem os três casos:

| Caso | 3ª equação | Posto | O que significa |
|---|---|---:|---|
| Única | x + 2y + z = 190 | 3 | Há exatamente uma resposta |
| Infinitas | 3x + 2y + 2z = 330 | 2 | A 3ª repete as outras (é a soma das duas primeiras) |
| Nenhuma | 3x + 2y + 2z = 350 | 2 | A 3ª contradiz as outras (mesmos coeficientes, total incompatível) |

No caso de infinitas soluções, sobra um grau de liberdade: das duas primeiras equações sai `x = 30` e `y + z = 120`, e qualquer par `(y, z)` com essa soma funciona.

Na aba **Planejamento** da janela dá para escolher um dos três casos com um clique ou digitar os próprios coeficientes e clicar em **Calcular**. O programa mostra o tipo de solução, a matriz escalonada, o posto e, quando a solução é única, os valores de `x`, `y` e `z` conferidos com o NumPy.

## 3. Determinante e inversa: e se os preços sumirem?

Se conhecemos as vendas (**V**) e os faturamentos (**F**), os preços podem ser recuperados resolvendo **V·P = F**, ou seja, **P = V⁻¹F**. Isso só funciona se a matriz de vendas for invertível, o que acontece quando o determinante é diferente de zero.

Aqui, **det(V) = 2750 ≠ 0**, então o sistema tem solução única e recuperamos exatamente os preços originais: **R$ 2.500, R$ 800 e R$ 150**. É o que a aba **Recuperar preços** mostra.

## 4. Espaço nulo: trocas que não mudam o faturamento

Quais mudanças nas quantidades vendidas mantêm o faturamento exatamente igual? Procuramos mudanças `(a, b, c)` tais que:

```
2500a + 800b + 150c = 0
```

Esse conjunto de mudanças é o **espaço nulo** (núcleo) da linha de preços. Duas trocas independentes que funcionam:

- **Troca A:** 8 computadores a menos e 25 monitores a mais → −8×2500 + 25×800 = R$ 0
- **Troca B:** 3 computadores a menos e 50 teclados a mais → −3×2500 + 50×150 = R$ 0

Qualquer combinação dessas duas trocas também mantém o faturamento. É o conteúdo da aba **Mesmo faturamento**.

> Manter o faturamento não significa manter o lucro nem a demanda: os custos e o interesse dos clientes por cada produto são diferentes. O espaço nulo mostra o que a matemática permite, não o que a empresa deve fazer.

## 5. Arredondamento e pivoteamento

O computador guarda números com precisão limitada, e isso pode quebrar a eliminação de Gauss se as equações forem usadas na ordem errada. Exemplo clássico:

```
10⁻²⁰x + y = 1
x + y = 2
```

A resposta correta é aproximadamente `x = 1`, `y = 1`. Sem trocar as linhas, o programa usa a primeira equação como pivô, o coeficiente minúsculo `10⁻²⁰` faz o cálculo perder o `x` no arredondamento e o resultado sai `x = 0`, errado. Com **pivoteamento parcial** — usar primeiro a linha de maior coeficiente na coluna — o resultado sai correto.

Por isso a função `resolver` do programa sempre escolhe, a cada coluna, a linha com o maior valor absoluto como pivô antes de eliminar as outras.

## O programa

| Arquivo | Para que serve |
|---|---|
| `techstore.py` | Mostra todos os cálculos no terminal, inclusive a comparação com o NumPy e o exemplo de arredondamento |
| `techstore_janela.pyw` | Versão com janela, abas e botões (Tkinter) |

### Como usar

1. Instale o Python.
2. Rode `pip install numpy` uma vez.
3. Para a versão com janela, dê dois cliques em `techstore_janela.pyw` (a extensão `.pyw` abre só a janela, sem console, no Windows). Para a versão de terminal, rode `python techstore.py`.

### Abas da janela

- **Faturamento:** tabela de vendas e faturamento por filial, com gráfico de barras.
- **Planejamento:** escolha um dos três casos de sistema linear ou digite seus números e clique em **Calcular**.
- **Recuperar preços:** mostra o determinante da matriz de vendas e os preços recuperados.
- **Mesmo faturamento:** as trocas do espaço nulo que não alteram o faturamento.

### Por dentro

A função `resolver` é o núcleo do programa: ela recebe a matriz aumentada do sistema, faz a eliminação de Gauss com pivoteamento parcial, conta o posto, identifica o tipo de solução (única, infinitas ou nenhuma) e, quando a solução é única, calcula `x`, `y` e `z` de baixo para cima, por substituição regressiva. Os dados do problema (filiais, vendas, preços e os três casos) ficam em constantes no topo do arquivo, e a interface é montada com Tkinter/ttk.
