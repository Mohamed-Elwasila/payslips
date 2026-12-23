FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ src/
# Run as a normal user. UID 1000 matches the first user on most Linux machines,
# so files written to the mounted data/ folder stay editable on the host.
RUN useradd --create-home --uid 1000 app && mkdir data && chown app:app data
USER app
EXPOSE 8501
CMD ["streamlit", "run", "src/dashboard.py", "--server.address", "0.0.0.0"]
