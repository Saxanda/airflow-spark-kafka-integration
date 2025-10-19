FROM apache/airflow:3.0.6

# OS deps (root)
USER root
RUN apt-get update \
  && apt-get install -y --no-install-recommends openjdk-17-jre-headless \
  && apt-get autoremove -yqq --purge \
  && apt-get clean \
  && rm -rf /var/lib/apt/lists/*
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64

# Python deps (as airflow)
USER airflow
ARG AIRFLOW_VERSION=3.0.6
ARG PYTHON_VERSION=3.12
COPY --chown=airflow:0 requirements.txt /requirements.txt
RUN python -m pip install --no-cache-dir \
    --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt" \
    -r /requirements.txt