import pandas as pd
import matplotlib.pyplot as plt
import os

# Crear carpeta images si no existe
os.makedirs('../images', exist_ok=True)

# Cargar datos
df = pd.read_csv('../data/Sample - Superstore.csv', encoding='latin1')

# Convertir fechas
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Ventas y profit total
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()

print("Total Sales:", total_sales)
print("Total Profit:", total_profit)

# Top productos por ventas
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

plt.figure()
top_products.plot(kind='bar')
plt.title('Top 10 productos por ventas')
plt.tight_layout()
plt.savefig('../images/top_products.png')

# Productos con menor profit
low_profit = df.groupby('Product Name')['Profit'].sum().sort_values().head(10)

plt.figure()
low_profit.plot(kind='bar')
plt.title('Productos con menor profit')
plt.tight_layout()
plt.savefig('../images/low_profit.png')

# Evolución mensual
monthly_sales = df.resample('ME', on='Order Date')['Sales'].sum()

plt.figure()
monthly_sales.plot()
plt.title('Evolución mensual de ventas')
plt.tight_layout()
plt.savefig('../images/monthly_sales.png')

print("Análisis completado. Revisar carpeta images.")