array.ndim  #muestra dimensiones del array 

array[0:6:2]  #muestra las posiciones pares en ese rango (sin incluir posición 7) 

array.copy()  #crea una copia del array 

array.view()  #muestra los datos del array original (cambiar la vista cambia el og) 

np.array([[[[10,20,30]]]], ndmin=4)  #Crea un array de 4 dimensiones 

newarr = arr.reshape(4, 3,)  #Crea un vista del array convertido a bidimensional. 4 filas 3 columnas.  

newarr = arr.reshape(4, 3, -1)  #el –1 hace que numpy calcule automaticamente la última dimensión (solo se puede usar un –1 por reshape). 

newarr = arr.reshape(-1)  #forma más fácil de aplanar 

for x in np.nditer(arr, flags=['buffered'], op_dtypes=['S']):   

    print(x)  #op_dtypes transforma temporalmente el tipo de dato mientras iteramos. 

 

for x in np.nditer(arr[:, ::2]):  # aquí iteramos todas las filas pero solo columnas pares 

    print(x) 

 

for idx, x in np.ndenumerate(arr): 

    print(idx, x) 

#Obtiene también los indices de cada elemento iterado 


arr = np.concatenate((arr1, arr2), axis=1)  #Une dos arrays por columnas (axis=1) 

arr = np.hstack((arr1, arr2))  #Stackea horizontalmente los dos arrays 

arr = np.vstack((arr1, arr2))  #Stackea verticalmente 

newarr = np.array_split(arr, 3)  #Divide el array en 3 partes 

Print(newarr[2])  #imprime la segunda división del array 

Hsplit()  #divide horizontalmente 

Vsplit()  #divide verticalmente 

Dsplit()  #divide en cuanto a profundidad 

x = np.where(arr % 2 == 0)  #devuelve índices donde el valor es par 

x = np.where(arr  ==  4)  #devuelve los indices donde el valor es = 4 

x = np.searchsorted(arr, 7)  #indica en qué posición debería insertarse el nº 7 para mantener el orden del array (Por ejemplo para mantener el orden creciente de numeros) 

x = np.searchsorted(arr, [2, 4, 6])  # Busca varios valores 

print(np.sort(arr))  #devuelve una copia ordenada sin modificar el array original 

#En arrays bidimensionales ordena cada fila de forma independiente 

 

# Filtra el array: True = Mantiene el valor   /   False = Lo elimina
arr = np.array([41, 42, 43, 44]) 

x = [True, False, True, False] 

newarr = arr[x] 

print(newarr) 

 

# Recorremos cada elemento del array 

for element in arr: 

  # Si el elemento es mayor que 42, añadimos True, si no, False 

  if element > 42: 

    filter_arr.append(True) 

  else: 

    filter_arr.append(False) 

 

# Recorre el array y aplica el filtro según la condición 

Forma rápida y optimizada: 

	filter_arr = arr > 42 

newarr = arr[filter_arr] 

 

mydataset = { 

  'cars': ["BMW", "Volvo", "Ford"], 

  'passings': [3, 7, 2] 

} 

myvar = pd.DataFrame(mydataset) 

Print(myvar) 

	#Creamos un diccionario y lo convertimos en dataset. 
    

midataframe = pd.DataFrame(mydataset,index = ["a","b","c"]) 

#Creamos un dataframe a partir del dataset 


data = { 

  "AI Model": ["Regresión lineal", "Regresión lógica", "Red Neuronal"], 

  "Accuracy": [0.82, 0.8, 0.96] 

} 

midataframe = pd.DataFrame(data,index = ["a","b","c"]) 

print("modelos de IA con precisión mayor de 0.85") 

midataframeFiltrado = midataframe[midataframe["Accuracy"] > 0.85] 

	#Filtra un dataframe donde la precision sea >0.85 
midataframeFiltrado = midataframe["Accuracy"]

print(df.loc[0,1])  #obtiene la primera fila y la segunda 


#Carga un JSON
import matplotlib
import pandas as pd
url_json = "https://raw.githubusercontent.com/Biuni/PokemonGO-Pokedex/master/pokedex.json"
df = pd.read_json(url_json)


#Cargar un csv
import pandas as pd
url = "https://raw.githubusercontent.com/MainakRepositor/Datasets/refs/heads/master/Breast%20Cancer%20Dataset.csv"
data_csv = pd.read_csv(url)
df = pd.DataFrame(data_csv)

#Comprobamos si tiene valores vacíos
print(df.isna().sum()) 
#Crea una copia sin valores vacíos
df_sin_vacios = df.dropna()
# Comprobamos duplicados Hacer despues de concat y merge
print(df.duplicated().sum())
#Eliminar duplicados
df.drop_duplicates(inplace=True)
#Modifica el df og eliminando valores vacíos
df.dropna(inplace=True)
#Reemplaza los valores vacíos por 130 en la columna Calorías
df.fillna({"Calories": 130}, inplace=True)
#Calcula la media y reemplaza los valores vacíos por la media (median para mediana)
x = df["Calories"].mean()
df.fillna({"Calories": x}, inplace=True)
#Reemplaza por la moda
x = df["Calories"].mode()[0]
df.fillna({"Calories": x}, inplace=True)
# Convierte automáticamente a tipo fecha
df["Date"] = pd.to_datetime(df["Date"], format="mixed", errors="coerce")
# Elimina filas con fechas inválidas
df.dropna(subset=["Date"], inplace=True)
# Texto a número
df["Calories"] = pd.to_numeric(df["Calories"], errors="coerce")
# Texto a categoría
df["Type"] = df["Type"].astype("category")
# Verifica el resultado
print(df.info())
# Comprobar Correlación
print(df.corr(numeric_only=True))

# Corregir manualmente un valor erróneo
df.loc[7, "Duration"] = 45
# Si todos los valores deben estar entre 30 y 120
for x in df.index:
    if df.loc[x, "Duration"] > 120:
        df.loc[x, "Duration"] = 120
# versión fácil
df.loc[df["Duration"] > 120, "Duration"] = 120
# Eliminar valores erróneos
df = df.drop(df[df["Duration"] > 120].index)
# Comprobar
print(df["Duration"].describe())




pd.options.display.max_rows = 5   # Limitamos el máximo de rows
print(df.to_string(5)) #Solo imprimirá 5 lineas
print(df.info())      # información general
print(df.shape)       # dimensiones (filas, columnas)
print(df.describe())  # estadísticas básicas de las columnas numéricas
print(df.columns)     # nombres de las columnas
print(felicidaddf.dtypes)   # nombres de las columnas y tipos de datos

#Cambiar índice a un df
pokemondf.set_index("Name", inplace=True)
print(pokemondf)

#Calcula el promedio de Attack por pokémon de Type1
promedios = pokemondf.groupby("Type 1")["Attack"].mean()
print(promedios)

#Crea un grafico
import pandas as pd
import matplotlib.pyplot as plt

promedios.sort_values(ascending=False).plot(kind="bar", figsize=(5,5), color="tomato")

plt.title("Felicidad medio por Región")
plt.xlabel("Región")
plt.ylabel("Puntuación media de felicidad")
plt.grid(axis="y", linestyle="--", alpha=0.9)
plt.tight_layout()
plt.show()

# Extrae valores de una columna únicos separados por espacios:
print(df['CarName'].str.split(' ').str[0].unique())

#Genera un diccionario con correciones para luego reemplazarlos
correciones = {
    "alfa-romero":"alfa-romeo",
    "maxda":"mazda",
    "Nissan":"nissan",
    "porcshce":"porsche",
    "toyouta":"toyota",
    "vokswagen":"volkswagen",
    "vw":"volkswagen",
}
#Crea una nueva columna a partir de otra y aplica las correcciones
df['Marca'] = df['CarName'].str.split(' ').str[0]
df['Marca'] = df['Marca'].replace(correciones,regex=True)

#Comprobar duplicados y eliminarlos
total_duplicados = df.duplicated().sum()
if(total_duplicados > 0):
    df = df.drop_duplicates()
print(f"Total de filas duplicadas: {total_duplicados}")

# Convertir todas las cadenas de texto a minúsculas
columnas_texto = df.select_dtypes(include=['object']).columns
for col in columnas_texto:
    df[col] = df[col].str.lower()


#Crear histograma y heatmap
import matplotlib.pyplot as plt
histograma1 = df[['horsepower','enginesize','curbweight','carwidth']]
columnas_viz = ['fueltype', 'carbody', 'drivewheel', 'enginetype']
histograma1.hist()
# Heatmap de correlación
# 1. Seleccionar solo las columnas numéricas para la correlación
columnas_numericas = df.select_dtypes(include=['float64', 'int64'])

# 2. Calcular la matriz de correlación
correlacion = columnas_numericas.corr()

# 3. Configurar el tamaño del gráfico
plt.figure(figsize=(15, 10))

# 4. Generar el heatmap
# annot=True -> Muestra los valores numéricos en cada celda
# cmap='coolwarm' -> Elige un mapa de color (azul=negativo, rojo=positivo)
# fmt='.2f' -> Formatea los números a 2 decimales
sns.heatmap(correlacion, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)

plt.title('Heatmap de Correlación de Variables Numéricas', fontsize=16)
plt.show()


# Crear una columna con categorías de precios basadas en un rango de 'price'
precios_medios_por_marca = df.groupby('Marca')['price'].mean()
rangos = [0, 10000, 20000, np.inf]
etiquetas = ['Budget', 'Medium', 'Highend']

categorias_de_marca = pd.cut(precios_medios_por_marca, bins=rangos, labels=etiquetas, right=False)
df['CategoriaPrecio'] = df['Marca'].map(categorias_de_marca)

# Verificamos el resultado
print("\nConteo de coches por Categoría de Precio:")
print(df['CategoriaPrecio'].value_counts())

print("\nEjemplo de cómo se ve en el DataFrame:")
print(df[['Marca', 'price', 'CategoriaPrecio']].head())


#Preparar datos para el modelo de entrenamiento
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

columnas_seleccionadas = [
    'price',            # Nuestra 'y' (objetivo)
    'enginesize',       # Numérica
    'horsepower',       # Numérica
    'curbweight',       # Numérica
    'carwidth',         # Numérica
    'fueleconomy',      # Numérica 
    'fueltype',         # Categórica
    'carbody',          # Categórica
    'drivewheel',       # Categórica
    'enginetype',       # Categórica
    'CategoriaPrecio'   # Categórica 
]

#Creamos un dataframe con las columnas seleccionadas
df_modelo = df[columnas_seleccionadas]

#Generamos los dummies de las variables categóricas
df_modelo_dummies = pd.get_dummies(df_modelo, drop_first=True)

y = df_modelo_dummies['price']
x = df_modelo_dummies.drop('price', axis=1)
print("--- 1. Separación X/y ---")
print("Dimensiones de X (predictoras):", x.shape)
print("Dimensiones de y (objetivo):", y.shape)

# --- 5.4: Realizar un train-test split (70% - 30%) ---
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=42)

print("\n--- 2. Train-Test Split ---")
print("Dimensiones de x_train (entrenamiento):", x_train.shape)
print("Dimensiones de x_test (prueba):", x_test.shape)

columnas_a_escalar = [
    'enginesize',
    'horsepower',
    'curbweight',
    'carwidth',
    'fueleconomy'
]

scaler = MinMaxScaler()
x_train[columnas_a_escalar] = scaler.fit_transform(x_train[columnas_a_escalar])
x_test[columnas_a_escalar] = scaler.transform(x_test[columnas_a_escalar])

print("\n--- 3. Escalado Min-Max (solo en x_train y X_test) ---")
print("Verificación (primeras 5 filas de x_train escalado):")
print(x_train.head())






pip install seaborn
pip install requests
pip install matplotlib
import matplotlib.pyplot as plt
import seaborn as sns
import requests