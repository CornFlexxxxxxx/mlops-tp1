FROM python:3.12-slim

WORKDIR /app

RUN pip install fastapi uvicorn scikit-learn joblib numpy pandas

COPY main.py .
COPY regression.joblib .

EXPOSE 8000

CMD ["python", "main.py"]