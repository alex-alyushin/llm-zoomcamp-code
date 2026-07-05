#!/usr/bin/env bash
set -Eeuo pipefail

source .env.kestra

export SECRET_GEMINI_API_KEY=$(printf %s "$GEMINI_API_KEY" | base64)
export SECRET_OPENAI_API_KEY=$(printf %s "$OPENAI_API_KEY" | base64)
export SECRET_TAVILY_API_KEY=$(printf %s "$TAVILY_API_KEY" | base64)

export POSTGRES_DATABASE
export POSTGRES_USERNAME
export POSTGRES_PASSWORD

export ADMIN_USERNAME
export ADMIN_PASSWORD

export GEMINI_API_KEY

cleanup() {
    docker compose down
}

trap cleanup EXIT INT TERM

docker compose up
