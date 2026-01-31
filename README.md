# DOE-Based Process Optimization Service

This project implements a backend service using Python, FastAPI, and Statsmodels to perform Design of Experiments (DOE) and ANOVA analysis to identify significant factors and optimize process performance.

## Features
- Factorial DOE generation
- ANOVA statistical analysis
- Identification of significant factors
- REST APIs using FastAPI
- Swagger UI for testing
- JSON-safe output handling

## Tech Stack
- Python 3.11
- FastAPI
- Statsmodels
- Pandas, NumPy, SciPy

## Project Structure
DOE-Optimization-Service/
├── main.py
├── requirements.txt
├── Dockerfile
├── README.md
└── .gitignore


## Installation & Run (Local)

```bash
git clone https://github.com/yourusername/DOE-Optimization-Service.git
cd DOE-Optimization-Service

python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
uvicorn main:app --reload


Open browser:
http://127.0.0.1:8000/docs


Sample API Input:
{
  "factors": {
    "Temperature": [50, 100],
    "Pressure": [1, 2]
  },
  "response": [20, 21, 25, 26, 30, 31, 28, 29]
}

Output:

 	ANOVA Table

	Significant factors

	Optimal parameters

Future Improvements

	Visualization dashboard

	Database integration

	ML-based optimization

	Cloud deployment





VIKAS MALVIYA


---
Dockerfile (for deployment)

Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]


