FROM python:3.10-slim@sha256:3f8e3e4b4a3a9c8d1f2d7b5c6e1a2b9c4d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /workspace

COPY access.log /workspace/access.log
