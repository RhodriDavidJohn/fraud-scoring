# Fraud Scoring (ML Engineering Portfolio Project)

## Introduction
This project is a learning exercise to develop my career into the ML Engineering domain.

## Set-up

### Virtual Environment

To set up your virtual environment you will need `uv` installed on your computer.

If you don't have `uv` installed you can run the below in your terminal to install it (only need to do this once):

```bash
# install uv once (macOS/Linux)
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Once you have `uv` installed on your computer run the following in the terminal from the project root directory to set up your virtual environment:

```bash
uv sync
```

### Tests

To run the test suite to check that the code is working on your computer simply run the following in your terminal from the project root directory:

```bash
uv run pytest
```