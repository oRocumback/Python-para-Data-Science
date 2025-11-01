# --- Início do Código da Aula 3 ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Vamos usar um novo conjunto de dados, mais adequado para relações
dados_investimento = pd.DataFrame({
'anos_de_experiencia': [1, 2, 3, 4, 5, 8, 10, 12, 15, 20],
'salario_anual_milhar': [45, 50, 60, 65, 70, 90, 100, 110, 120, 150]
})
# Visualizando os dados
print(dados_investimento)

plt.figure(figsize=(10, 6)) # Define o tamanho da figura
sns.histplot(dados_investimento['salario_anual_milhar'], kde=True) # kde=True desenha uma linha de densidade
plt.title('Distribuição dos Salários Anuais')
plt.xlabel('Salário Anual (em milhares de R$)')
plt.ylabel('Frequência (Contagem)')
plt.show() # Exibe o gráfico

# Objetivo: Aplicar os conceitos de Histograma e Gráfico de Dispersão criar um novo conjunto de dados. Você usará as bibliotecas pandas, matplotlib e seaborn para investigar a distribuição de preços de imóveis e a relação entre o tamanho e o preço.
dados_imoveis = pd.DataFrame({
'tamanho_m2': [30, 50, 70, 90, 110, 150, 200, 250, 300, 400],
'preco_milhar': [150, 200, 250, 300, 350, 450, 500, 600, 700, 900]
})