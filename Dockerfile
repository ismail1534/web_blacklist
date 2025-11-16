FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && \
    apt-get install -y iputils-ping && \
    rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir flask gunicorn

COPY src/ /app/

RUN echo "BCT{byp4ss_7h3_bl4ckl1s7}" > /flag.txt

EXPOSE 3000

CMD ["gunicorn", "--bind", "0.0.0.0:3000", "app:app"]