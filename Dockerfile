FROM python:3.10-slim

WORKDIR /app

RUN pip install "fastapi[standard]"
COPY main.py .
CMD [ "fastapi", "dev", "main.py", "--host", "0.0.0.0" ]