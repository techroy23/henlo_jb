# =============================================================================
# HENlo Jailbreak - Docker Image
# =============================================================================
# Multi-stage build:
#   Stage 1 (builder):   Installs vita-sdk toolchain to optionally recompile
#                        payloads. The pre-compiled payloads from the repo
#                        are used at runtime if no rebuild is needed.
#   Stage 2 (runtime):   Slim Python 3 image that serves static files.
#
# The Vita SDK toolchain (vita-cross) is only needed for BUILDING payloads.
# At runtime we just serve the already-compiled files over HTTP.
# =============================================================================

# ---------------------------------------------------------------------------
# Stage 1: Builder (optional - recompile payloads)
# ---------------------------------------------------------------------------
# This stage installs the PSP Vita cross-compilation toolchain.
# It is used only if you want to rebuild the bootstrap/payload from source.
# If you are fine with the pre-compiled payloads shipped in the repo,
# you can skip this stage entirely and use the runtime stage directly.
#
# NOTE: The vita-sdk is installed via the official Dockerfile from
#       https://github.com/vitasdk/vdpm - we use their prebuilt Docker image
#       for reliability rather than building vdpm from source.
# ---------------------------------------------------------------------------

# FROM ghcr.io/vitasdk/vitasdk:latest as builder
#
# WORKDIR /henlo_jb
# COPY . .
#
# # Install xxd (part of vim-common) for the prepare script
# RUN apt-get update && apt-get install -y --no-install-recommends \
#     vim-common \
#     && rm -rf /var/lib/apt/lists/*
#
# # Run the prepare script to compile bootstrap and payload
# RUN chmod +x prepare_jb.sh && ./prepare_jb.sh


# ---------------------------------------------------------------------------
# Stage 2: Runtime (serves files)
# ---------------------------------------------------------------------------
# Uses the lightweight Python 3 slim image. The HENlo server is a simple
# static file server - no heavy dependencies needed.
# ---------------------------------------------------------------------------

FROM python:3.12-slim

# Metadata
LABEL org.opencontainers.image.title="henlo_jb" \
      org.opencontainers.image.description="HENlo jailbreak web server for PlayStation Vita" \
      org.opencontainers.image.source="https://github.com/SKGleba/henlo_jb"

# Expose the port the server listens on (matches server.py / server_py3.py)
EXPOSE 8888

# Set working directory
WORKDIR /app

# Copy all repository files into the container
COPY . /app/

# Ensure the Python 3 server script is executable
RUN chmod +x server_py3.py

# Verify that required files are present
RUN test -f index.html && test -d go/ && echo "HENlo files OK"

# Use the Python 3 compatible server (original server.py is Python 2 only)
# server_py3.py reads PORT from environment (defaults to 8888)
ENV PORT=8888

# Run as non-root for security
RUN useradd -m -s /bin/bash henlo
USER henlo

# Serve files on port 8888
CMD ["python3", "/app/server_py3.py"]
