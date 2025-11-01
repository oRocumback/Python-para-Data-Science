import pandas as pd
dados_pets = {
'NomePet': ['Floco', 'Rex', 'Mia', 'Thor', 'Bolinha', 'Luna'],
'Especie': ['Cachorro', 'Cachorro', 'Gato', 'Cachorro', 'Gato', 'Cachorro'],
'Idade': [3, 8, 2, 12, 5, 1],
'Peso_kg': [15, 25, 4, 30, 6, 8],
'Vacinado': [True, True, False, True, True, False]
}

df_pets = pd.DataFrame(dados_pets)
print("--- Clínica Veterinária ---")
print(df_pets)

# Tarefas (Filtros):
# 1. Filtro Simples: Crie um DataFrame pets_gatos que contenha apenas os
# animais da espécie 'Gato'.

pets_gatos = df_pets[df_pets['Especie'] == 'Gato']

print(pets_gatos)
# 2. Filtro Numérico: Crie um DataFrame pets_pesados que contenha apenas os
# animais com 'Peso_kg' maior que 20.
pets_pesados = df_pets[df_pets['Peso_kg'] >= 20] 
print(pets_pesados)
# 3. Filtro Combinado (E): Crie um DataFrame pets_idosos_grandes que
# contenha 'Cachorro' E 'Idade' maior que 7.

pets_idosos_grandes = df_pets[(df_pets['Especie'] == 'Cachorro') & (df_pets['Idade'] >= 7)]

print(pets_idosos_grandes)

# Exercício 2: Supermercado (Estoque)
# Crie o DataFrame df_estoque e filtre os produtos que precisam de reposição ou estão
# em promoção.

dados_estoque = {
'Produto': ['Arroz', 'Feijão', 'Óleo', 'Sal', 'Macarrão', 'Café'],
'Categoria': ['Grãos', 'Grãos', 'Mercearia', 'Mercearia', 'Massas', 'Mercearia'],
'Qtd_Estoque': [50, 15, 10, 100, 40, 5],
'Preco_Unit': [25.00, 8.00, 7.50, 3.00, 6.00, 15.00]
}

df_estoque = pd.DataFrame(dados_estoque)
print("\n--- Controle de Estoque ---")
print(df_estoque)

# Tarefas (Filtros):
# 1. Filtro Simples: Crie um DataFrame estoque_baixo que mostre apenas
# produtos onde a 'Qtd_Estoque' é menor ou igual a 10.

estoque_baixo = df_estoque[df_estoque['Qtd_Estoque'] <= 10]
print(estoque_baixo)

# 2. Filtro Combinado (OU): Crie um DataFrame reposicao_urgente que mostre
# produtos da categoria 'Grãos' OU da categoria 'Mercearia'.
reposicao_urgente = df_estoque[(df_estoque['Categoria'] == 'Grãos') | (df_estoque['Categoria'] == 'Mercearia')]
print(reposicao_urgente)

# 3. Filtro Combinado (E): Crie um DataFrame oferta_graos que mostre
# produtos da categoria 'Grãos' E que tenham 'Preco_Unit' menor que 10.00.

oferta_graos = df_estoque[(df_estoque['Categoria'] == 'Grãos') & (df_estoque['Preco_Unit'] < 10.00)]
print(oferta_graos)

# Exercício 3: Desempenho Acadêmico
# Crie o DataFrame df_alunos e filtre os alunos com base em seu desempenho e frequência.

dados_alunos = {
'Matricula': [101, 102, 103, 104, 105, 106],
'Nome': ['Ana', 'Bruno', 'Carla', 'Daniel', 'Elisa', 'Fábio'],
'Nota_Final': [8.5, 6.0, 9.5, 4.0, 7.0, 5.5],
'Faltas': [2, 5, 0, 10, 1, 3]
}
df_alunos = pd.DataFrame(dados_alunos)
print("\n--- Desempenho Acadêmico ---")
print(df_alunos)

# Tarefas (Filtros):
# 1. Filtro de Aprovação (Conceitual): Usando a lógica do exemplo , crie um
# DataFrame aprovados que contenha apenas alunos com 'Nota_Final' maior ou
# igual a 7.0.
aprovados = df_alunos[df_alunos['Nota_Final'] >= 7.0]
print(aprovados)

# 2. Filtro de Reprovação por Falta: Crie um DataFrame reprovados_falta que
# contenha alunos com 'Faltas' maior que 5.
reprovados_falta = df_alunos[df_alunos['Faltas'] > 5]
print(reprovados_falta)

# 3. Filtro de Aluno Exemplar (E): Crie um DataFrame alunos_exemplares que
# contenha alunos com 'Nota_Final' maior que 9.0 E 'Faltas' igual a 0.
alunos_exemplares = df_alunos[(df_alunos['Nota_Final'] > 9.0) & (df_alunos['Faltas'] == 0)]
print(alunos_exemplares)

# Exercício 4: Vendas da Equipe
# Crie o DataFrame df_vendas e filtre os dados para analisar o desempenho dos
# vendedores.

dados_vendas = {
'Vendedor': ['Rafael', 'Bia', 'Carlos', 'Rafael', 'Bia', 'Carlos'],
'Regiao': ['Sul', 'Sudeste', 'Nordeste', 'Sudeste', 'Sul', 'Sudeste'],
'Valor_Venda': [1200, 1500, 800, 2000, 1800, 1300],
'Tipo': ['Online', 'Presencial', 'Online', 'Online', 'Presencial', 'Presencial']
}
df_vendas = pd.DataFrame(dados_vendas)
print("\n--- Vendas da Equipe ---")
print(df_vendas)

# Tarefas (Filtros):
# 1. Filtro de Vendedor: Crie um DataFrame vendas_bia que mostre apenas as
# vendas feitas pela vendedora 'Bia'.
vendas_bia = df_vendas[df_vendas['Vendedor'] == 'Bia']
print(vendas_bia)

# 2. Filtro de Alto Valor: Crie um DataFrame vendas_altas que mostre apenas
# vendas com 'Valor_Venda' maior que 1400.
vendas_altas = df_vendas[df_vendas['Valor_Venda'] > 1400]
print(vendas_altas)
# 3. Filtro Combinado (OU): Crie um DataFrame vendas_foco que mostre vendas
# da Região 'Sul' OU da Região 'Sudeste'.

vendas_foco = df_vendas[(df_vendas['Regiao'] == 'Sul') | (df_vendas['Regiao'] == 'Sudeste')]
print(vendas_foco)

# 4. Filtro Diferente de (!=): Crie um DataFrame vendas_nao_online que mostre
# todas as vendas que não são do 'Tipo' 'Online'. (Dica: use o operador !=).
vendas_nao_online = df_vendas[df_vendas['Tipo'] != 'Online']
print(vendas_nao_online)

# Exercício 5: Imobiliária
# Crie o DataFrame df_imoveis e filtre os anúncios que correspondem aos critérios dos
# clientes.

dados_imoveis = {
'Bairro': ['Centro', 'Praia', 'Centro', 'Norte', 'Praia', 'Sul'],
'Tipo': ['Apartamento', 'Casa', 'Apartamento', 'Apartamento', 'Casa', 'Casa'],
'Area_m2': [60, 120, 45, 80, 150, 90],
'Preco_Aluguel': [1500, 2800, 1200, 1600, 3500, 2000],
'Quartos': [2, 3, 1, 2, 4, 3]
}
df_imoveis = pd.DataFrame(dados_imoveis)
print("\n--- Imobiliária ---")
print(df_imoveis)

# Tarefas (Filtros):
# 1. Filtro Simples (Tipo): Crie um DataFrame apenas_casas que mostre apenas
# imóveis do 'Tipo' 'Casa'.

apenas_casas = df_imoveis[df_imoveis['Tipo'] == 'Casa']
print(apenas_casas)
# 2. Filtro de Custo (E): Crie um DataFrame aluguel_acessivel que mostre
# imóveis com 'Preco_Aluguel' menor que 2000 E localizados no 'Centro'.
aluguel_acessivel = df_imoveis[(df_imoveis['Preco_Aluguel'] < 2000) & (df_imoveis['Bairro'] == 'Centro')]
print(aluguel_acessivel)

# 3. Filtro de Cliente Exigente (E): Crie um DataFrame cliente_praia que queira
# imóveis na 'Praia' , que sejam 'Casa' , E que tenham 'Area_m2' maior que 130.

cliente_praia = df_imoveis[(df_imoveis['Bairro'] == 'Praia') & (df_imoveis['Tipo'] == 'Casa') & (df_imoveis['Area_m2'] > 130)]
print(cliente_praia)

# 4. Filtro de Opções (OU): Crie um DataFrame opcoes_pequenas que mostre
# imóveis com 1 quarto OU 2 quartos.
opcoes_pequenas = df_imoveis[(df_imoveis['Quartos'] == 1) | (df_imoveis['Quartos'] == 2)]
print(opcoes_pequenas)
