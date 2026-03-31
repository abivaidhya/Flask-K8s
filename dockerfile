FROM python:3.9

WORKDIR /app
COPY . .

RUN pip install flask redis
RUN pip install flask redis psycopg2-binary

CMD ["python", "app.py"]