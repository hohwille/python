check:
  ruff format .
  ruff check --fix .
  unset VIRTUAL_ENV && uv run mypy src/

test:
  uv run pytest test/unit -v
