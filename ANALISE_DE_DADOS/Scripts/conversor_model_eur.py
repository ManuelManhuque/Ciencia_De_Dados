import pandas as pd

# 🔹 1. Ler o dataset no formato internacional (separador vírgula, ponto como decimal)
df = pd.read_csv("shopping_data_inter.csv")

# 🔹 2. Converter todas as colunas numéricas para o formato europeu (vírgula como decimal)
for col in ["idade", "preco", "faturamento"]:
    if col in df.columns:
        # Formatar com 2 casas decimais e trocar ponto por vírgula
        df[col] = df[col].apply(lambda x: f"{x:.2f}".replace(".", ",") if pd.notnull(x) else x)

# 🔹 3. Salvar no modelo europeu (separador ;)
df.to_csv("shopping_data_eur.csv", sep=";", index=False, encoding="utf-8")

print("✅ Dataset convertido para o modelo europeu e salvo em 'dataset_europeu.csv'")
