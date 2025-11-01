# DataFrame com notas de alunos em diferentes turmas.
import pandas as pd
# # --- Amostra 1: Desempenho de Alunos ---
dados_alunos = {
'aluno': ['Ana', 'Bruno', 'Carla', 'David', 'Elisa', 'Fábio', 'Gabriela', 'Helio'],
'turma': ['A', 'B', 'A', 'B', 'A', 'B', 'A', 'B'],
'nota_final': [8.5, 7.0, 9.0, 5.5, 9.5, 6.5, 7.5, 8.0],
'faltas': [2, 5, 1, 6, 0, 4, 3, 2]
}
df_alunos = pd.DataFrame(dados_alunos)
print("--- Amostra 1: Desempenho de Alunos ---")
print(df_alunos)

# Exercícios (Amostra 1):
# 1. Laço for (Conceitual): Crie uma lista separada com os nomes dos alunos: lista_alunos = ['Ana', 'Bruno',
# 'Carla', ...]. Use um laço for para iterar sobre essa lista e imprimir uma mensagem de boas-vindas para cada
# um (ex: "Boas-vindas, Ana!").

lista_alunos = ['Ana', 'Bruno', 'Carla', 'David', 'Elisa', 'Fábio', 'Gabriela', 'Helio']
for aluno in lista_alunos:
    print(f"Boas-vindas, {aluno}!")

# 2. Laço for (com range): Use um laço for com range(1, 4) para simular a impressão dos "Top 3" alunos,
# imprimindo "Rank 1", "Rank 2", "Rank 3".

for rank in range(1,4): 
    print(f"Rank {rank}")
# 3. groupby (Média): Calcule a média da nota_final para cada turma. Qual turma teve o melhor desempenho
# médio?

medida_turma = df_alunos.groupby('turma')['nota_final'].mean()
print(medida_turma)

resposta = 'turma A' if medida_turma['A'] > medida_turma['B'] else 'turma B'
print(f"A resposta é: {resposta}")
# 4. groupby (Soma): Calcule o total de faltas por turma.

faltas = df_alunos.groupby('turma')['faltas'].sum()
print(faltas)
# 5. groupby (Contagem): Quantos alunos (contagem de linhas) existem em cada turma?

# Amostra 2: Pedidos de Restaurante
# DataFrame simulando pedidos em um restaurante, com pratos, categorias e preços.
# import pandas as pd
# # --- Amostra 2: Pedidos de Restaurante ---
# dados_pedidos = {
# 'mesa': [1, 2, 1, 3, 2, 1, 3, 2],
# 'categoria': ['Principal', 'Bebida', 'Sobremesa', 'Principal', 'Bebida', 'Principal', 'Sobremesa', 'Principal'],
# 'item': ['Carbonara', 'Refrigerante', 'Tiramisu', 'Lasanha', 'Água', 'Pizza', 'Pudim', 'Steak'],
# 'preco': [45.00, 8.00, 22.00, 50.00, 6.00, 48.00, 18.00, 65.00]
# }
# df_pedidos = pd.DataFrame(dados_pedidos)
# print("\n--- Amostra 2: Pedidos de Restaurante ---")
# print(df_pedidos)

# Exercícios (Amostra 2):
# 1. Laço for (Conceitual): Crie uma lista com os item pedidos. Use um laço for para imprimir cada item,
# formatado como "Preparando: Carbonara".
# 2. groupby (Soma): Qual foi o valor total faturado (soma do preco) por categoria de item (Principal, Bebida,
# Sobremesa)?
# 3. groupby (Média): Qual o preço médio dos itens em cada categoria?
# 4. groupby (Soma): Qual foi o gasto total (soma do preco) por mesa?
# 5. groupby (Múltiplas Funções): Usando .agg(), mostre o faturamento sum (Total) e a count (No de Pedidos)
# para cada categoria.

# Amostra 3: Inventário de E-commerce
# DataFrame de inventário de produtos, com departamentos e quantidade em estoque.
# import pandas as pd
# # --- Amostra 3: Inventário de E-commerce ---
# dados_inventario = {
# 'departamento': ['Eletrônicos', 'Livros', 'Eletrônicos', 'Roupas', 'Livros', 'Eletrônicos', 'Roupas', 'Roupas'],
# 'item': ['Fone de Ouvido', 'Dom Casmurro', 'Mouse', 'Camiseta', 'O Gene', 'Teclado', 'Calça Jeans', 'Meias'],
# 'estoque': [50, 120, 80, 200, 90, 60, 150, 300],
# 'preco_unitario': [150.00, 40.00, 80.00, 60.00, 55.00, 220.00, 120.00, 25.00]
# }
# df_inventario = pd.DataFrame(dados_inventario)
# print("\n--- Amostra 3: Inventário de E-commerce ---")
# print(df_inventario)

# Exercícios (Amostra 3):
# 1. Laço for (Conceitual): Obtenha uma lista de departamentos únicos (ex:
# df_inventario['departamento'].unique()). Use um laço for para imprimir uma mensagem como "Verificando
# inventário do departamento: Eletrônicos".
# 2. groupby (Soma): Qual é a quantidade total de itens em estoque por departamento?
# 3. groupby (Média): Qual é o preço unitário médio dos produtos em cada departamento?
# 4. groupby (Contagem): Quantos tipos diferentes de produtos (linhas) existem por departamento?
# 5. Desafio groupby: Primeiro, crie uma nova coluna no DataFrame chamada valor_total_estoque (que é
# estoque * preco_unitario). Depois, use groupby para calcular o valor total (soma da nova coluna) do estoque
# por departamento.