#!/usr/bin/env bash
set -euo pipefail
# Administrator only / 僅管理員 / 仅管理员. Do not run as coding agent.
sudo apt-get update
sudo apt-get install -y build-essential cmake unzip curl git openssl \
  python3 python3-venv openjdk-21-jdk ffmpeg libgl1-mesa-dev \
  libegl1-mesa-dev libglew-dev libglfw3-dev xvfb
