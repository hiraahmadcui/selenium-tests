FROM python:3.9-slim
RUN apt-get update && apt-get install -y chromium chromium-driver
RUN pip install pytest selenium
WORKDIR /app
COPY . .
CMD ["pytest", "test_app.py", "-v"]
