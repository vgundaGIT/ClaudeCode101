# Project: My Python API

## Stack
- Python 3.x
- FastAPI for the web framework
- Uvicorn as the ASGI server
- Virtual environment in ./venv

## Conventions
- All routes go in routes/
- Keep main.py minimal (just app setup)
- Use type hints everywhere
- Write a docstring for every function

## Run the app
source venv/bin/activate
uvicorn main:app --reload