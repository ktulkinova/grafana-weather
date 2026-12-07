FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir requests==2.34.2 influxdb-client==1.50.0
COPY *.py ./
CMD ["python", "-u", "job.py"]
