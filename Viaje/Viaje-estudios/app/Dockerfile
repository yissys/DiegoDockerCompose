FROM python:3.14.0-alpine3.22
WORKDIR /app
COPY requirements.txt .
RUN apk add --no-cache build-base libffi-dev openssl-dev \
 && python -m pip install --no-cache-dir -r requirements.txt \
 && apk del build-base
COPY . .
EXPOSE 8000

CMD ["gunicorn", "-b", "0.0.0.0:8000", "wsgi:app"]