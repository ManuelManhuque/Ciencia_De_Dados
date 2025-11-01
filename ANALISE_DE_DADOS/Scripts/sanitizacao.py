import pandas as pd

# 1. Ler o ficheiro CSV
# Substitui "shopping_data.csv" pelo nome do teu ficheiro
df = pd.read_csv("customer_shopping_data.csv")

# ==============================
# 1º PONTO: Ajustar formato das datas
# ==============================
df['invoice_date'] = pd.to_datetime(df['invoice_date'], format='%d/%m/%Y')
df['invoice_date'] = df['invoice_date'].dt.strftime('%Y-%m-%d')

# ==============================
# 2º PONTO: Criar coluna "Total" (faturamento)
# ==============================
df['total'] = df['quantity'] * df['price']

# ==============================
# 3º PONTO: Normalizar campos categóricos
# ==============================
# Capitalizar (primeira letra maiúscula, resto minúscula)
categorical_cols = ['gender', 'category', 'payment_method', 'shopping_mall']
for col in categorical_cols:
    df[col] = df[col].str.strip().str.capitalize()

# Extra: tratar sinônimos em "Category"
# Exemplo: Clothing vs Clothes → uniformizar para "Clothing"
df['category'] = df['category'].replace({
    'Clothes': 'Clothing',
    'Eletronics': 'Electronics',  # caso haja erro de digitação
    'Food': 'Food & Beverage'
})

# ==============================
# 4º PONTO: Validar Idades
# ==============================
# Substituir valores inválidos por NaN
df.loc[(df['age'] < 10) | (df['age'] > 100), 'age'] = None

# Criar faixas etárias
bins = [18, 25, 35, 45, 60, 100]
labels = ['18-25', '26-35', '36-45', '46-60', '60+']
df['age_group'] = pd.cut(df['age'], bins=bins, labels=labels, right=True)

# ==============================
# Ver os primeiros registos tratados
# ==============================
print(df.head())

# Guardar dataset limpo
df.to_csv("customer_shopping_data_clean.csv", index=False)
