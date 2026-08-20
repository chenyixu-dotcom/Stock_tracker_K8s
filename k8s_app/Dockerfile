FROM python:3.12-slim

WORKDIR /app

COPY requirment.txt .
RUN pip install -r requirment.txt
COPY . .

CMD ["python", "stock_tracker.py"]