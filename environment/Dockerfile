FROM python:3.11@sha256:7fca2df201542db9232b551db50cf4c4930d4baad691dbc973e1720cbf1b3756

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log

# Do NOT copy solution_hint.py - that leaks the solution!
