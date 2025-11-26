FROM python:3.10-slim
ENV DEBIAN_FRONTEND = noninteractive
# directorio de trabajo
WORKDIR /app

# Instala dependencias
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        libgl1 \
        libglib2.0-0 \
        libopencv-dev \
        && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#Codigo
COPY src/ /app/src/
COPY weights/ /app/weights/
COPY tests/ /app/tests/

# puerto por defecto de Uvicorn/FastAPI
EXPOSE 8000

# Comando de inicio del servidor Uvicorn para ejecutar la aplicación
CMD ["uvicorn", "src.app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "1"]
