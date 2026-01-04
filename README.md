# ⚖️ Preditor de Obesidade - Tech Challenge FIAP

Sistema completo de previsão de níveis de obesidade utilizando Machine Learning, com interface web interativa e API REST.

## 📋 Sobre o Projeto

Este projeto foi desenvolvido como parte do Tech Challenge da FIAP e consiste em um sistema de classificação de obesidade baseado em dados de saúde e hábitos de vida. O sistema utiliza um modelo de Machine Learning (Random Forest) treinado com dados de obesidade para prever o nível de obesidade de uma pessoa com base em suas características pessoais e hábitos.

## 🎯 Funcionalidades

- **Interface Web Interativa**: Formulário intuitivo desenvolvido com Streamlit
- **API REST**: Endpoint para previsão de obesidade via requisições HTTP
- **Modelo ML**: Random Forest treinado para classificar 7 níveis de obesidade
- **Dockerizado**: Aplicação completamente containerizada para fácil deployment

## 🏗️ Estrutura do Projeto

```
Tech Challenge/
│
├── api/                          # API Flask
│   ├── app.py                    # Aplicação Flask com endpoint de predição
│   └── Dockerfile                # Container da API
│
├── front/                        # Frontend Streamlit
│   ├── main.py                   # Interface web do usuário
│   └── Dockerfile                # Container do frontend
│
├── ml/                           # Machine Learning
│   ├── tech_challenge.py         # Script de treinamento do modelo
│   ├── Obesity.csv               # Dataset de obesidade
│   └── Dockerfile                # Container para treinar o modelo
│
├── docker-compose.yml            # Orquestração dos containers
├── pyproject.toml                # Dependências do projeto
├── .dockerignore                 # Arquivos ignorados no build Docker
└── README.md                     # Este arquivo
```

## 🧠 Modelo de Machine Learning

### Dataset
- **Fonte**: Dataset de obesidade com múltiplas características
- **Registros**: Dados de saúde e hábitos de vida
- **Features**: 17 características incluindo:
  - Dados pessoais (gênero, idade, altura, peso)
  - Histórico familiar
  - Hábitos alimentares (consumo de vegetais, refeições, água)
  - Atividade física
  - Uso de tecnologia
  - Meio de transporte

### Classificações
O modelo prevê 7 níveis de obesidade:
1. **Peso Insuficiente** ⚠️
2. **Peso Normal** ✅
3. **Sobrepeso Nível I** ⚠️
4. **Sobrepeso Nível II** ⚠️
5. **Obesidade Tipo I** 🚨
6. **Obesidade Tipo II** 🚨
7. **Obesidade Tipo III** 🚨🚨

### Algoritmo
- **Modelo**: Random Forest Classifier
- **Estimadores**: 100 árvores
- **Split**: 80% treino / 20% teste
- **Acurácia**: Alta precisão na classificação

## 🛠️ Tecnologias Utilizadas

### Backend
- **Python 3.11**
- **Flask** - Framework web para API REST
- **Pydantic** - Validação de dados

### Machine Learning
- **Scikit-learn** - Treinamento do modelo
- **Pandas** - Manipulação de dados
- **Joblib** - Serialização do modelo

### Frontend
- **Streamlit** - Interface web interativa
- **Requests** - Comunicação com a API

### DevOps
- **Docker** - Containerização
- **Docker Compose** - Orquestração de containers

## 🚀 Como Executar

### Opção 1: Com Docker (Recomendado)

#### Pré-requisitos
- Docker instalado
- Docker Compose instalado

#### Passos
```bash
# 1. Clone o repositório (ou navegue até a pasta)
cd "Tech Challenge"

# 2. Build e iniciar todos os containers
docker-compose up --build

# 3. Aguarde a inicialização
# O container ML irá treinar o modelo primeiro
# A API iniciará em seguida na porta 5000
# O Frontend estará disponível na porta 8501
```

#### Acessar a Aplicação
- **Frontend**: http://localhost:8501
- **API**: http://localhost:5000

#### Comandos Úteis
```bash
# Rodar em background
docker-compose up -d --build

# Ver logs
docker-compose logs -f

# Parar containers
docker-compose down

# Reconstruir tudo do zero
docker-compose down -v && docker-compose up --build
```

### Opção 2: Execução Local

#### Pré-requisitos
- Python 3.11+
- UV ou pip instalado

#### Passos

1. **Instalar dependências**
```bash
# Com UV
uv sync

# Ou com pip
pip install -r pyproject.toml
```

2. **Treinar o modelo**
```bash
cd ml
python tech_challenge.py
```

3. **Iniciar a API** (em um terminal)
```bash
cd api
python app.py
```

4. **Iniciar o Frontend** (em outro terminal)
```bash
cd front
streamlit run main.py
```

5. **Acessar**: http://localhost:8501

## 📡 API Endpoints

### POST /predict
Realiza a predição do nível de obesidade.

**Request Body (JSON):**
```json
{
  "Gender": 0,
  "Age": 25,
  "Height": 1.70,
  "Weight": 70.0,
  "family_history": 1,
  "FAVC": 1,
  "FCVC": 2,
  "NCP": 3,
  "CAEC": 1,
  "SMOKE": 0,
  "CH2O": 2,
  "SCC": 0,
  "FAF": 1,
  "TUE": 1,
  "CALC": 1,
  "MTRANS_Automobile": 1,
  "MTRANS_Bike": 0,
  "MTRANS_Motorbike": 0,
  "MTRANS_Public_Transportation": 0,
  "MTRANS_Walking": 0
}
```

**Response (JSON):**
```json
{
  "resultado": "Peso Normal ✅"
}
```

**Códigos de Status:**
- `200`: Predição realizada com sucesso
- `400`: Erro na validação dos dados
- `500`: Erro interno do servidor

## 💡 Como Usar a Interface

1. **Acesse** http://localhost:8501
2. **Preencha os dados** do formulário:
   - Dados pessoais (gênero, idade, altura, peso)
   - Hábitos alimentares
   - Atividades e rotina
3. **Clique em "Calcular Previsão"**
4. **Visualize o resultado** da classificação

## 🐛 Troubleshooting

### Erro de conexão entre frontend e API
```bash
# Verifique se todos os containers estão rodando
docker ps

# Verifique os logs
docker-compose logs api
docker-compose logs frontend
```

### Modelo não encontrado
```bash
# Reconstrua os containers e volumes
docker-compose down -v
docker-compose up --build
```

### Porta já em uso
Edite o `docker-compose.yml` para usar outras portas:
```yaml
ports:
  - "NOVA_PORTA:8501"  # Frontend
  - "NOVA_PORTA:5000"  # API
```

## 📊 Variáveis e Encodings

### Variáveis Binárias
- **Gender**: 0 = Feminino, 1 = Masculino
- **family_history**: 0 = Não, 1 = Sim
- **FAVC** (Alta caloria): 0 = Não, 1 = Sim
- **SMOKE** (Fuma): 0 = Não, 1 = Sim
- **SCC** (Monitora calorias): 0 = Não, 1 = Sim

### Variáveis Ordinais
- **FCVC** (Vegetais): 1-3 (Pouco a Muito)
- **NCP** (Refeições): 1-4
- **CH2O** (Água): 1-3
- **FAF** (Atividade Física): 0-3
- **TUE** (Tempo eletrônico): 0-2
- **CAEC/CALC**: 0 = Não, 1 = Às vezes, 2 = Frequentemente, 3 = Sempre

### Variáveis Categóricas (One-Hot)
- **MTRANS** (Transporte): Automobile, Bike, Motorbike, Public_Transportation, Walking

## 👥 Autor

Desenvolvido como parte do Tech Challenge - FIAP Data Visualization

## 📝 Licença

Este projeto é de uso acadêmico.

---

**⚙️ Status**: Em desenvolvimento | **📅 Última atualização**: Janeiro 2026
