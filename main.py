import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Leer el archivo iris.csv
data = pd.read_csv('iris.csv')

# Gráficas de dispersión
# Se ajustan los nombres de columnas para que coincidan con el archivo iris.csv estándar
variables = ['sepal.length', 'sepal.width', 'petal.length', 'petal.width']
hue_column = 'variety' if 'variety' in data.columns else None
sns.pairplot(data, vars=variables, hue=hue_column)
plt.suptitle('Gráficas de Dispersión de las Variables del Iris', y=1.02)
plt.show()

# Medidas de tendencia central
variables = ['sepal.length', 'sepal.width', 'petal.length', 'petal.width']
for var in variables:
    print(f"Variable: {var}")
    print(f"Media: {data[var].mean()}")
    print(f"Media Recortada (10%): {stats.trim_mean(data[var], 0.1)}")
    print(f"Mediana: {data[var].median()}")
    print(f"Moda: {data[var].mode()[0]}")
    print(f"Varianza: {data[var].var()}")
    print(f"Desviación Estándar: {data[var].std()}")
    print("\n")

# Histogramas
for var in variables:
    plt.figure(figsize=(8, 4))
    sns.histplot(data[var], kde=True)
    plt.title(f'Histograma de {var}')
    plt.xlabel(var)
    plt.ylabel('Frecuencia')
    plt.show()

# Diagramas de caja
for var in variables:
    plt.figure(figsize=(8, 4))
    sns.boxplot(x=data[var])
    plt.title(f'Diagrama de Caja de {var}')
    plt.xlabel(var)
    plt.show()

