FROM python:3.11-slim

WORKDIR /app

# Copiar arquivos de dependências
COPY ../pyproject.toml .

# Instalar dependências
RUN pip install --no-cache-dir pandas scikit-learn joblib

# Copiar código e dados
COPY . .

# Comando para treinar o modelo
CMD ["python", "tech_challenge.py"]
