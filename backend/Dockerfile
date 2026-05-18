FROM python:3.13-slim

WORKDIR /app

COPY requitments.txt .
RUN pip install --no-cache-dir -r requitments.txt

COPY . .

EXPOSE 8001

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
