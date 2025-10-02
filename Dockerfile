# 1. Base image
FROM python:3.11-slim

# 2. Pracovní adresář
WORKDIR /app

# 3. Instalace závislostí
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Zkopíruj projekt
COPY . .

# 5. Port pro Streamlit
EXPOSE 8501

# 6. Spusť Streamlit
CMD ["streamlit", "run", "app/chatbot.py", "--server.port=8501", "--server.address=0.0.0.0"]
