# AI Form to JSON Converter

Converts free-text user input into clean JSON following a strict schema using OpenAI.

## Setup

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

4. Run the server:
```bash
uvicorn app.main:app --reload
```

## API Endpoints

### POST `/api/v1/convert`
Full conversion with JSON Schema definition.

**Request:**
```json
{
  "text": "My name is John Doe, I'm 30 years old, email: john@email.com",
  "schema_definition": {
    "type": "object",
    "properties": {
      "name": {"type": "string"},
      "age": {"type": "integer"},
      "email": {"type": "string"}
    },
    "required": ["name", "email"]
  }
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "name": "John Doe",
    "age": 30,
    "email": "john@email.com"
  }
}
```

### POST `/api/v1/quick-convert`
Simplified conversion with field list.

**Request:**
```json
{
  "text": "Contact Sarah at sarah@company.com, phone 555-1234",
  "fields": [
    {"name": "name", "type": "string", "description": "Person's name"},
    {"name": "email", "type": "string"},
    {"name": "phone", "type": "string"}
  ]
}
```

## Docs

Interactive API docs available at: `http://localhost:8000/docs`
