import pandas as pd 

path = "C:\\Users\\bruno\\ibmec\\Extracao_prep_dados\\data-extraction-course\\data\Aula 05\\Curta_e_Media_Julho_2024.csv"

df = pd.read_csv(path)

# Inspecionar 
df.info()
df.head(10)

# Quantificar duplicadas 
porcentagem_duplicadas = df.duplicated().mean() * 100
print(f"Porcentagem de linhas duplicadas: {porcentagem_duplicadas:.2f}%")

# Nulos 
porcentagem_nulos = df.isnull().mean() * 100
print(porcentagem_nulos)

