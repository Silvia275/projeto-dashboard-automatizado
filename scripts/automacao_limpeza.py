import pandas as pd
import numpy as np
import os

print("🚀 Iniciando o processo de ETL (Extração, Transformação e Carga)...")

# Garantir que o Python encontre o caminho correto dos arquivos, independente de onde o script seja executado
caminho_atual = os.path.dirname(os.path.abspath(__file__))
caminho_dados_brutos = os.path.join(caminho_atual, "../dados/dados_brutos.csv")
caminho_dados_limpos = os.path.join(caminho_atual, "../dados/dados_limpos.xlsx")

# 1. EXTRAÇÃO: Ler o arquivo bruto
df = pd.read_csv(caminho_dados_brutos, sep=";")

# 2. TRANSFORMAÇÃO (Limpeza dos Dados)

# A) Corrigir os nomes dos clientes (remover espaços e deixar apenas as primeiras letras maiúsculas)
df['Cliente'] = df['Cliente'].str.strip() # Remove espaços extras no início e fim
df['Cliente'] = df['Cliente'].str.title() # Transforma "carlos santos" em "Carlos Santos"

# B) Forçar a coluna de Quantidade a ser numérica (o que for texto virará NaN/nulo temporariamente)
df['Quantidade'] = pd.to_numeric(df['Quantidade'], errors='coerce')
# Substituir o erro "abc" (que virou NaN) por 1 (para não perder o registro da venda)
df['Quantidade'] = df['Quantidade'].fillna(1).astype(int)

# C) Corrigir os Preços (ajustar a vírgula decimal para ponto, para o Python entender como número decimal)
df['Preco_Unitario'] = df['Preco_Unitario'].astype(str).str.replace(',', '.').astype(float)

# D) Padronizar as Datas para o formato correto (ANO-MÊS-DIA)
df['Data'] = pd.to_datetime(df['Data'], errors='coerce', dayfirst=True).dt.strftime('%Y-%m-%d')

# E) Criar uma nova métrica de BI: Faturamento Total por linha (Quantidade * Preço)
df['Faturamento_Total'] = df['Quantidade'] * df['Preco_Unitario']

# 3. CARGA: Salvar o arquivo limpo prontinho para o Excel usar
df.to_excel(caminho_dados_limpos, index=False, engine='openpyxl')

print("✅ Dados limpos e exportados com sucesso para 'dados/dados_limpos.xlsx'!")