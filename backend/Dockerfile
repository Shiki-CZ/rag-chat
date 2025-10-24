# 1. Base image
FROM python:3.11-slim

# 2. Pracovní adresář
WORKDIR /app

# 3. Instalace requirements
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Kopíruj zbytek backendu
COPY backend/ .

# 5. Exponuj port (FastAPI / uvicorn)
EXPOSE 8000

# 6. Start příkaz
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]