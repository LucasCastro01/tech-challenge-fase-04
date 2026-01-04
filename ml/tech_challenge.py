import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv('Obesity.csv')

df['Obesity'].groupby(df['Obesity']).count()

round_cols = ['FAF','FCVC','NCP','CH2O','TUE']
for col in round_cols:
  df[col] = df[col].apply(lambda x: round(x))

categoricos = ['Gender','family_history','FAVC','CAEC','SMOKE','SCC','CALC','MTRANS','Obesity']
df_categorica = df[categoricos]

df_categorica.head()

tabela = pd.crosstab(df['Obesity'], df['family_history'])

ordem_logica = [
    'Insufficient_Weight',
    'Normal_Weight',
    'Overweight_Level_I',
    'Overweight_Level_II',
    'Obesity_Type_I',
    'Obesity_Type_II',
    'Obesity_Type_III'
]

tabela = tabela.reindex(ordem_logica)

le = LabelEncoder()

colunas_binarias = ['Gender', 'family_history', 'FAVC', 'SMOKE', 'SCC']
for col in colunas_binarias:
    df[col] = le.fit_transform(df[col])

map_caec = {'no': 0, 'Sometimes': 1, 'Frequently': 2, 'Always': 3}
df['CAEC'] = df['CAEC'].map(map_caec)

map_calc = {'no': 0, 'Sometimes': 1, 'Frequently': 2, 'Always': 3}
df['CALC'] = df['CALC'].map(map_calc)

mapa_obesidade = {
    'Insufficient_Weight': 0,
    'Normal_Weight': 1,
    'Overweight_Level_I': 2,
    'Overweight_Level_II': 3,
    'Obesity_Type_I': 4,
    'Obesity_Type_II': 5,
    'Obesity_Type_III': 6
}

df['Obesity'] = df['Obesity'].map(mapa_obesidade)

df = pd.get_dummies(df, columns=['MTRANS'], dtype=int)

X = df.drop('Obesity', axis=1)
y = df['Obesity']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

modelo = RandomForestClassifier(n_estimators=100, random_state=42)
modelo.fit(X_train, y_train)

joblib.dump(modelo, 'modelo_obesidade.pkl')