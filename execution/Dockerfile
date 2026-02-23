FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install pika paramiko
CMD ["python", "executor.py"]

