# Base image for the pdfparser Cloud Agent environment.
# Ubuntu 24.04 ships Python 3.12 but not the venv/pip modules by default,
# so install them here (a stable system dependency) alongside git and curl.
FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        python3 \
        python3-venv \
        python3-pip \
        git \
        curl \
        ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# The default non-root user shipped with the ubuntu:24.04 image.
USER ubuntu
