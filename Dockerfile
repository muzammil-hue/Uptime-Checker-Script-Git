FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir requests

COPY check.py sites.txt ./

CMD ["python", "check.py"]
