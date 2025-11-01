import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# ============================
# 1. Carregar o CSV
# ============================
df = pd.read_csv("shopping_data_inter.csv", parse_dates=["data_fatura"])

# ============================
# 2. Preparar os dados RFM
# ============================

# Data de referência (última data do dataset)
ref_date = df["data_fatura"].max() + pd.Timedelta(days=1)

# Calcular R, F, M por cliente
rfm = df.groupby("id_cliente").agg({
    "data_fatura": lambda x: (ref_date - x.max()).days,   # Recência
    "numero_fatura": "nunique",                          # Frequência
    "faturamento": "sum"                                 # Valor Monetário
}).reset_index()

rfm.columns = ["id_cliente", "Recência", "Frequência", "Valor_Monetário"]

# ============================
# 3. Criar scores (1 a 5)
# ============================
r_score = pd.qcut(rfm["Recência"], 5, labels=[5,4,3,2,1])   # Quanto menor a recência, melhor
f_score = pd.qcut(rfm["Frequência"].rank(method="first"), 5, labels=[1,2,3,4,5])
m_score = pd.qcut(rfm["Valor_Monetário"], 5, labels=[1,2,3,4,5])

rfm["R"] = r_score.astype(int)
rfm["F"] = f_score.astype(int)
rfm["M"] = m_score.astype(int)

# ============================
# 4. Criar RFM Score e Segmentos
# ============================
rfm["RFM_Score"] = rfm["R"].astype(str) + rfm["F"].astype(str)

# Mapear segmentos (em português)
seg_map = {
    r'[1-2][1-2]': 'Hibernando',
    r'[1-2][3-4]': 'Em risco',
    r'[1-2]5': 'Não podemos perder',
    r'3[1-2]': 'Quase a dormir',
    r'33': 'Necessitam atenção',
    r'[3-4][4-5]': 'Clientes leais',
    r'41': 'Promissores',
    r'51': 'Novos clientes',
    r'[4-5][2-3]': 'Potenciais leais',
    r'5[4-5]':'Campeões'
}

rfm["Segmento"] = rfm["RFM_Score"].replace(seg_map, regex=True)

# ============================
# 5. Resultados
# ============================

print("📊 Primeiros clientes com classificação RFM:")
print(rfm.head())

# Estatísticas por segmento (traduzidas)
resumo = rfm.groupby("Segmento")[["Recência","Frequência","Valor_Monetário"]].agg(
    Média_Recência=("Recência","mean"),
    Média_Frequência=("Frequência","mean"),
    Média_Valor=("Valor_Monetário","mean"),
    Quantidade_Clientes=("Recência","count")
).reset_index()

print("\n📈 Resumo por Segmento:")
print(resumo)

# ============================
# 6. Visualização melhorada
# ============================
plt.figure(figsize=(10,6))
ax = sns.countplot(data=rfm, y="Segmento", order=rfm["Segmento"].value_counts().index, palette="viridis")

# Adicionar rótulos com número de clientes
for container in ax.containers:
    ax.bar_label(container, fmt='%d clientes')

plt.title("Distribuição de Clientes por Segmento RFM", fontsize=14)
plt.xlabel("Número de Clientes")
plt.ylabel("Segmento")
plt.show()
