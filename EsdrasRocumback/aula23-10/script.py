# Crie três variáveis (nota1, nota2, nota3) com valores numéricos e calcule:
# soma total das notas;
# média aritmética;
# diferença entre a maior e a menor nota.
n1 = 7 
n2 = 8.7 
n3 = 4.2

soma_notas = n1 + n2 + n3 
print("Soma das notas:", soma_notas)

media_notas = soma_notas / 3
print("Média aritmética das notas:", media_notas) 

diferenca_notas = max( n1, n2, n3) - min(n1, n2, n3)
print("Diferença entre a maior e menor nota:", diferenca_notas)

# 2. Declare uma variável chamada nome_aluno e atribua seu nome a ela.
# Exiba na tela a mensagem:

nome_aluno = "Esdras Rocumback"
print("Nome do aluno:", nome_aluno)

# 3. Calcule o dobro de uma nota e a metade de outra, armazenando os resultados em novas variáveis.
dobro_n1 = n1 * 2
metade_n2 = n2 / 2 


# 4. Explique, com suas palavras, o que acontece quando usamos o sinal = em Python.
Resposta4 = "Quando usamos esse sinal, nós atribuímos um valor a uma variável. É como se a variável fosse uma caixa e o sinal fosse o ato de colocar algo dentro dessa caixa"

# 5. Crie um DataFrame com 5 alunos e suas notas finais.
# Calcule:
# Média (.mean())
# Mediana (.median())
# Moda (.mode()[0])

import pandas as pd 
data = pd.DataFrame({
    'Aluno': ['Esdras', 'Lourenço', 'Rocumback', 'Duarte', 'Gabrielle'],
    'Nota': [8, 3.5, 6.8, 7.5, 10],
})

media_notas = data['Nota'].mean()
print(f"A média dos alunos é: {media_notas:.2f}")

mediana_notas = data['Nota'].median()
print(f"A mediana dos alunos é: {mediana_notas:.2f}")

moda_notas = data['Nota'].mode()[0]
print(f"A nota mais comum foi: {moda_notas:.2f}")

# 6. Interprete os resultados: o que acontece quando há notas muito altas ou muito baixas?

Resposta6 = "Quando temos notas muito altas ou muito baixas, elas terminam influenciando na média, o que termina não representando com precisão o rendimento da turma"

# 7. Adicione uma nova coluna chamada faltas com valores entre 0 e 5.

# Calcule a média de faltas e verifique se existe correlação entre faltas e nota média (interpretação
# livre).

data['Faltas'] = [2, 0, 1, 3, 0]
print(data)

media_faltas = data['Faltas'].mean()
print(f"A média de faltas é: {media_faltas:.2f}")

# 8. Crie um DataFrame com notas de 10 alunos.
# Calcule:
# o valor máximo e mínimo,
# a amplitude (diferença entre eles),
# a variância (.var()),
# e o desvio padrão (.std()).

data2 = pd.DataFrame({
    'Aluno': ['Esdras', 'Eduardo', 'Gustavo', 'Luigi', 'Bia', 'Juliana', 'Yasmin', 'Gabrielle', 'Nicolas', 'Gabriel'],
    'Nota': [8, 9.4, 4.7, 9.3, 5.3, 6.75, 6, 10, 7.4, 7.5],
})

amplitude = data2['Nota'].max() - data2['Nota'].min()
variancia = data2['Nota'].var()
desvio_padrao = data2['Nota'].std()

print(data2)
print(f"Amplitude das notas: {amplitude:.2f}") 
print(f"Variância das notas: {variancia:.2f}")
print(f"Desvio padrão das notas: {desvio_padrao:.2f}")

# 9. Interprete o desvio padrão obtido: quanto maior ele for, o que isso indica sobre as notas?

Resposta9 = "Quanto maior o desvio padrão, mais dispersas estão as notas em relação à média. Isso indica que os alunos têm desempenhos variados, com alguns tirando notas muito altas e outros muito baixas."
# 10. Crie duas colunas de notas representando duas turmas (ex: Turma A e Turma B).
# Compare o desvio padrão das duas turmas e explique qual é mais consistente.

data3 = pd.DataFrame({
    'AlunosA': ['Esdras', 'Eduardo', 'Gustavo', 'Luigi', 'Bia', 'Juliana', 'Yasmin', 'Gabrielle', 'Nicolas', 'Gabriel'],
    'Turma_A': [8, 9.4, 4.7, 9.3, 5.3, 6.75, 6, 10, 7.4, 7.5],
    'AlunosB': ['Ana', 'Bruno', 'Carla', 'Diego', 'Elisa', 'Felipe', 'Giovana', 'Hugo', 'Isabela', 'João'],
    'Turma_B': [7, 6.5, 7.8, 8.0, 6.9, 7.2, 7.5, 8.1, 6.8, 7.0],
})  
desvio_padrao_A = data3['Turma_A'].std()
desvio_padrao_B = data3['Turma_B'].std()
print(data3)
print(f"Desvio padrão da Turma A: {desvio_padrao_A:.2f}")
print(f"Desvio padrão da Turma B: {desvio_padrao_B:.2f}")

Resposta10 = "A Turma B é mais consistente, pois possui um desvio padrão menor. Isso indica que as notas dos alunos da Turma B estão mais próximas da média, enquanto a Turma A apresenta uma maior variação nas notas."

# 11. Imagine que você trabalha numa fábrica.
# Foram coletados os seguintes comprimentos (em mm) de parafusos produzidos por duas máquinas:
data4 = pd.DataFrame({
'maquina_A': [50.1, 50.0, 49.9, 50.0, 49.8, 50.2, 50.0, 50.1, 49.9, 50.0],
'maquina_B': [52.5, 47.0, 50.0, 51.5, 48.0, 46.5, 53.0, 50.5, 49.0, 52.0]
})
# Calcule a média e o desvio padrão de cada máquina.

media_A = data4['maquina_A'].mean()
print(f"Média da máquina A: {media_A:.2f}")
desvio_padrao_A = data4['maquina_A'].std()
print(f"Desvio padrão da máquina A: {desvio_padrao_A:.2f}")

media_B = data4['maquina_B'].mean()
print(f"Média da máquina B: {media_B:.2f}")
desvio_padrao_B = data4['maquina_B'].std()
print(f"Desvio padrão da máquina B: {desvio_padrao_B:.2f}")



# Qual das duas é mais confiável (produz peças com menor variação)?

Resposta11 = "A máquina A, pois possui um desvio padrão menor (0.12)."
# Justifique sua resposta usando os valores obtidos.

# 12. Em sua opinião, por que bibliotecas como Pandas são importantes quando trabalhamos com grandes
# volumes de dados?

Resposta12 = "São importantes porque ajudam a manipular grandes volumes de dados."

# 13. Cite um exemplo real em que o cálculo de média, mediana e desvio padrão poderia ser útil em uma
# empresa ou projeto pessoal.

Resposta13 = "Em uma empresa de vendas, para analisar o desempenho dos vendedores. Pode ajudar a entender o desempenho geral, enquanto o desvio padrão pode indicar a consistência das vendas entre os vendedores."