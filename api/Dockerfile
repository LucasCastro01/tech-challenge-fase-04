FROM python:3.11-slim

WORKDIR /app

# Copiar arquivos de dependências
COPY ../pyproject.toml .

# Instalar dependências
RUN pip install --no-cache-dir flask pydantic

# Copiar código da aplicação
COPY . .

# Expor porta da API
EXPOSE 5000

# Comando para rodar a aplicação
CMD ["python", "app.py"]
