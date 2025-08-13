import pandas as pd

df = pd.read_excel('data_A1_2025.xlsx', header=[0, 1])

series_dfs = []
for col in df.columns.levels[0]:
    if not col or col == '':
        continue
    date_col = (col, 'Date')
    price_col = (col, 'Last Price')
    if date_col in df.columns and price_col in df.columns:
        temp = df[[date_col, price_col]].dropna()
        temp.columns = ['Date', col]  # Directly set column names
        print(f"\nColumns after renaming for {col}:", temp.columns)  # Debug print
        temp['Date'] = pd.to_datetime(temp['Date'], dayfirst=True, errors='coerce')
        temp = temp.set_index('Date')
        series_dfs.append(temp[[col]])

df_final = pd.concat(series_dfs, axis=1).sort_index()
print(df_final)
df_final.to_excel('aligned_data_A1_2025.xlsx')