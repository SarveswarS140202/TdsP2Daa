# TdsP2Daa

FastAPI-based Data Analyst Agent.

## Run locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Test:
```bash
curl -X POST "http://localhost:8000/api/" -F "questions.txt=@examples/wikipedia/questions.txt"
```

## Docker
```bash
docker build -t tdsp2daa .
docker run -p 8000:8000 tdsp2daa
```
