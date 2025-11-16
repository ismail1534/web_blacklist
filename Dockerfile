FROM python:3.10-slim

WORKDIR /app

RUN pip install --no-cache-dir flask gunicorn

COPY src/ /app/

RUN echo "BCT{byp4ss_th3_bl4ckl1st}" > /flag.txt

EXPOSE 3000

CMD ["gunicorn", "--bind", "0.0.0.0:3000", "app:app"]
