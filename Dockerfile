FROM python:3.11-slim

WORKDIR /

COPY 13_tkachenko.py /13_tkachenko.py

CMD ["python", "/13_tkachenko.py"]