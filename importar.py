import sqlite3
import pandas as pd

# 1. Conecta ao banco de dados
conn = sqlite3.connect('database.db')

# Lendo arquivo csv
df = pd.read_csv('Base_Dados/automobile_dataset.csv')

# 3. Salva os dados do CSV dentro do banco na tabela 'automobile_dataset'
df.to_sql('automobile_dataset', conn, if_exists='replace', index=False)

# 4. Fecha a conexão
conn.close()

print("Dados importados com sucesso para a tabela 'automobile_dataset'!")
