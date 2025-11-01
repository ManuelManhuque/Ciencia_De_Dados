import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==============================
# 1. Carregar dataset limpo (modelo internacional)
# ==============================
df = pd.read_csv("shopping_data_inter.csv")  # separador vírgula
df.columns = df.columns.str.strip()  # remover espaços extras

# Converter datas e garantir tipos numéricos
df['data_fatura'] = pd.to_datetime(df['data_fatura'])
df['idade'] = pd.to_numeric(df['idade'], errors='coerce')
df['preco'] = pd.to_numeric(df['preco'], errors='coerce')
df['faturamento'] = pd.to_numeric(df['faturamento'], errors='coerce')
df['quantidade'] = pd.to_numeric(df['quantidade'], errors='coerce')

# ==============================
# 2. Métricas básicas
# ==============================
total_transacoes = df['numero_fatura'].nunique()
total_clientes = df['id_cliente'].nunique()
total_faturamento = df['faturamento'].sum()
ticket_medio = df['faturamento'].mean()
total_produtos_vendidos = df['quantidade'].sum()

print("=== Métricas Básicas ===")
print("Total de transações:", total_transacoes)
print("Total de clientes únicos:", total_clientes)
print("Faturamento total:", round(total_faturamento, 2))
print("Ticket médio por compra:", round(ticket_medio, 2))
print("Total de produtos vendidos:", total_produtos_vendidos)

# ==============================
# 3. Produtos mais vendidos
# ==============================
top_produtos = df.groupby('categoria')['quantidade'].sum().sort_values(ascending=False)
print("\n=== Produtos mais vendidos ===")
print(top_produtos)

plt.figure(figsize=(8,5))
sns.barplot(x=top_produtos.values, y=top_produtos.index, palette='viridis')
plt.title("Produtos Mais Vendidos (Quantidade)")
plt.xlabel("Quantidade Vendida")
plt.ylabel("Categoria")
plt.tight_layout()
plt.show()

# ==============================
# 4. Faturamento por categoria
# ==============================
faturamento_por_categoria = df.groupby('categoria')['faturamento'].sum().sort_values(ascending=False)
print("\n=== Faturamento por Categoria ===")
print(faturamento_por_categoria)

plt.figure(figsize=(8,5))
sns.barplot(x=faturamento_por_categoria.values, y=faturamento_por_categoria.index, palette='magma')
plt.title("Faturamento por Categoria")
plt.xlabel("Faturamento Total")
plt.ylabel("Categoria")
plt.tight_layout()
plt.show()

# ==============================
# 5. Análise temporal - Receita Mensal
# ==============================
receita_mensal = df.groupby(df['data_fatura'].dt.to_period('M'))['faturamento'].sum()
print("\n=== Receita Mensal ===")
print(receita_mensal)

plt.figure(figsize=(10,5))
receita_mensal.plot(kind='line', marker='o')
plt.title("Faturamento Mensal")
plt.xlabel("Mês")
plt.ylabel("Faturamento")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# ==============================
# 6. Segmentação de Clientes
# ==============================
# a) Por gênero
faturamento_por_genero = df.groupby('genero')['faturamento'].sum()
print("\n=== Faturamento por Gênero ===")
print(faturamento_por_genero)

plt.figure(figsize=(6,4))
faturamento_por_genero.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['#ff9999','#66b3ff'])
plt.title("Participação no Faturamento por Gênero")
plt.ylabel("")
plt.tight_layout()
plt.show()

# b) Por faixa etária
faturamento_por_faixa = df.groupby('faixa_etaria')['faturamento'].sum()
print("\n=== Faturamento por Faixa Etária ===")
print(faturamento_por_faixa)

plt.figure(figsize=(8,5))
sns.barplot(x=faturamento_por_faixa.index, y=faturamento_por_faixa.values, palette='coolwarm')
plt.title("Faturamento por Faixa Etária")
plt.xlabel("Faixa Etária")
plt.ylabel("Faturamento Total")
plt.tight_layout()
plt.show()

# ==============================
# 7. Método de Pagamento
# ==============================
faturamento_por_pagamento = df.groupby('metodo_pagamento')['faturamento'].sum()
print("\n=== Faturamento por Método de Pagamento ===")
print(faturamento_por_pagamento)

plt.figure(figsize=(6,4))
faturamento_por_pagamento.plot(kind='bar', color='skyblue')
plt.title("Faturamento por Método de Pagamento")
plt.xlabel("Método de Pagamento")
plt.ylabel("Faturamento Total")
plt.tight_layout()
plt.show()

# ==============================
# 8. Loja / Shopping Mall
# ==============================
faturamento_por_mall = df.groupby('centro_comercial')['faturamento'].sum().sort_values(ascending=False)
print("\n=== Faturamento por Loja / Shopping ===")
print(faturamento_por_mall)

plt.figure(figsize=(8,5))
sns.barplot(x=faturamento_por_mall.values, y=faturamento_por_mall.index, palette='spring')
plt.title("Faturamento por Loja / Shopping")
plt.xlabel("Faturamento Total")
plt.ylabel("Loja / Shopping")
plt.tight_layout()
plt.show()
