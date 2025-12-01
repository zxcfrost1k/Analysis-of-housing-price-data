import pandas as pd


# Читаем датасет
df = pd.read_csv('dataset.csv', sep=None, engine='python')

# Выписываем ненужные столбцы
columns_to_drop = ['number', 'okato', 'district', 'quarter_cad_number',
                   'street', 'realestate_type_code',
                   'doc_type', 'year_build', 'wall_material_code',
                   'period_start_date', 'currency', 'floor']

# Удаляем их
df = df.drop(columns=columns_to_drop)

# Очищаем пустые значения
df_clean = df.replace(['', ' ', ' '], pd.NA).dropna()
df = df.dropna(subset=['region_code'])

# Преобразуем столбцы в правильный тип данных
df['region_code'] = df['region_code'].astype(int)
df['city'] = df['city'].astype(str)
df['purpose_code'] = df['purpose_code'].astype(str)
df['area'] = df['area'].astype(float)
df['deal_price'] = pd.to_numeric(df['deal_price'], errors='coerce').astype(int)

# Удаляем строки, в которых описаны нежилые помещения и здания
df = df[~((df['purpose_code'] != '206002000000') & (df['purpose_code'] != '204002000000'))]

# Очищаем остатки
df = df[~(df['city'] == 'nan')]

# Вместо кода для простоты подпишем квартира/дом
df = df.rename(columns={'purpose_code': 'type_of_accommodation'})
df['type_of_accommodation'] = df['type_of_accommodation'].replace('206002000000', 'Квартира')
df['type_of_accommodation'] = df['type_of_accommodation'].replace('204002000000', 'Дом')

# Сохраняем новый датасет
df.to_csv('data_on_accommodation_prices.csv', index=False)
