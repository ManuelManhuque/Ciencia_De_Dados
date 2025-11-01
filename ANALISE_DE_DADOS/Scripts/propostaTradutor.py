import pandas as pd

# 🔹 1. Ler o dataset traduzido já em português
df = pd.read_csv("shopping_data_inter.csv")

# 🔹 2. Garantir que colunas numéricas estão no formato correto (não texto)
numericas = [ "quantidade", "preco", "faturamento"]
for col in numericas:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# 🔹 3. Salvar no modelo europeu (separador ; e encoding compatível)
df.to_csv("shopping_data_eurMelhora.csv", sep=";", index=False, encoding="utf-8-sig")

print("✅ Dataset salvo em 'shopping_data_eur.csv' no formato europeu (com acentos corretos).")
