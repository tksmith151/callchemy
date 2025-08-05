#!/usr/bin/bash
uv run isort .
uv run ruff format
uv run ruff check
uv run pytest --cov=callguard