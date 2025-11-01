import pandas as pd

# Carregar dataset
df = pd.read_csv("shopping_data_inter.csv")

# 1. Traduzir nomes das colunas
# df = df.rename(columns={
#     "invoice_no": "numero_fatura",
#     "customer_id": "id_cliente",
#     "gender": "genero",
#     "age": "idade",
#     "category": "categoria",
#     "quantity": "quantidade",
#     "price": "preco",
#     "payment_method": "metodo_pagamento",
#     "invoice_date": "data_fatura",
#     "shopping_mall": "centro_comercial",
#     "total": "faturamento",
#     "age_group": "faixa_etaria"
# })

# # 2. Traduzir valores categóricos
# df["genero"] = df["genero"].replace({
#     "Male": "Masculino",
#     "Female": "Feminino"
# })

df["metodo_pagamento"] = df["metodo_pagamento"].str.strip().str.lower().replace({
    "Credit card": "Cartão de Crédito",
    "creditcard": "Cartão de Crédito",
    "credit card ": "Cartão de Crédito",
    "creditcard ": "Cartão de Crédito",
    "credit card": "Cartão de Crédito",
    "credit card": "Cartão de Crédito",
    "Debit card": "Cartão de Débito",
    "debitcard": "Cartão de Débito",
    "debit card": "Cartão de Débito",
    "cash": "Dinheiro",
    "Cash": "Dinheiro"
})

# df["categoria"] = df["categoria"].replace({
#     "Clothing": "Vestuário",
#     "Shoes": "Calçados",
#     "Technology": "Tecnologia",
#     "Cosmetics": "Cosméticos",
#     "Food & beverage": "Alimentação e Bebidas",
#     "Books": "Livros",
#     "Toys": "Brinquedos",
#     "Souvenir": "Lembranças"
# })

# # 3. Garantir que colunas numéricas sejam numéricas
# df["idade"] = pd.to_numeric(df["idade"], errors="coerce")
# df["preco"] = pd.to_numeric(df["preco"], errors="coerce")
# df["faturamento"] = pd.to_numeric(df["faturamento"], errors="coerce")

# 4. Salvar corrigido para Power BI
df.to_csv("shopping_data_inter2.csv", index=False, encoding="utf-8-sig")

print("✅ Dataset traduzido e corrigido salvo como shopping_data_pt.csv")
print(df.head())
