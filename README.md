# Names API

A simple FastAPI application to manage a list of names with CRUD operations stored in JSON.

## Features

- **GET** `/records` – Retrieve all records or filter by name (substring match, case-insensitive).
- **POST** `/records` – Update a record's `age`, `first_name`, `last_name` by name.
- **DELETE** `/records` – Delete a record by name.

## Project Structure

```
.
├── main.py           # FastAPI application
├── names.json        # JSON data file (records with name, age, first_name, last_name)
├── requirements.txt  # Python dependencies
├── .gitignore        # Git ignore patterns
└── README.md         # This file
```

## Installation

### Prerequisites

- Python 3.8+
- pip

### Local Setup

1. **Clone the repository** (if on GitHub):
   ```bash
   git clone https://github.com/<your-username>/names-api.git
   cd names-api
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - **Windows**:
     ```bash
     .\venv\Scripts\Activate.ps1
     ```
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running Locally

```bash
python main.py
```

The API will start at `http://127.0.0.1:8000`.

### Interactive API docs

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Examples

### Get all records
```bash
curl http://127.0.0.1:8000/records
```

### Get records by name (substring match)
```bash
curl "http://127.0.0.1:8000/records?name=somen"
```

### Update a record
```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"name":"somen kumar","age":31,"first_name":"Somen","last_name":"Kumar"}' \
  http://127.0.0.1:8000/records
```

### Delete a record
```bash
curl -X DELETE "http://127.0.0.1:8000/records?name=manoj"
```

## Deployment

### Deploy to GitHub Pages (Static Docs)

The FastAPI auto-generated docs can be hosted, but for a working API you need a server.

### Deploy to Heroku / Railway / Render

1. **Update `main.py`** for production (remove `reload=True`):
   ```python
   uvicorn.run(app, host="0.0.0.0", port=8000)
   ```

2. **Create a `Procfile`** (for Heroku):
   ```
   web: uvicorn main:app --host 0.0.0.0 --port $PORT
   ```

3. **Push to GitHub** and connect to your hosting platform (e.g., Render, Railway, Heroku).

### Deploy to AWS / Google Cloud / Azure

Use Docker (optional `Dockerfile` below) and deploy to container services.

#### Optional Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t names-api .
docker run -p 8000:8000 names-api
```

## GitHub Setup

1. **Create a new repository on GitHub** (without README or .gitignore).

2. **Initialize Git locally** (if not already done):
   ```bash
   git init
   git config user.name "Your Name"
   git config user.email "your.email@example.com"
   ```

3. **Add and commit**:
   ```bash
   git add .
   git commit -m "Initial commit: Names API with CRUD operations"
   ```

4. **Add remote and push**:
   ```bash
   git remote add origin https://github.com/<your-username>/names-api.git
   git branch -M main
   git push -u origin main
   ```

5. **Generate a GitHub Personal Access Token** (if using HTTPS):
   - Go to GitHub Settings → Developer settings → Personal access tokens
   - Create a token with `repo` scope
   - Use it as your password when prompted

## File Structure on GitHub

```
names-api/
├── main.py
├── names.json
├── requirements.txt
├── .gitignore
├── Procfile (optional, for Heroku)
├── Dockerfile (optional, for containers)
└── README.md
```

## License

MIT License (or your preferred license)

## Support

For questions or issues, open a GitHub issue or contact the maintainer.
