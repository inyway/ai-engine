# AI Engine

FastAPI service exposing [ai-core](https://github.com/inyway/ai-core) skills via HTTP.

## Architecture

```
ai-engine (HTTP Gateway)
    │
    ├── routers/content.py     # HTTP endpoints
    ├── services/content_service.py  # Thin wrapper
    │
    └── imports → ai-core (Brain)
                    ├── content/classifier.py  # Classification logic
                    ├── content/prompt.py      # Prompts
                    └── llm/client.py          # LLM calls
```

**Key principle**: ai-engine contains NO LLM logic. All intelligence lives in ai-core.

## Quick Start

### Local Development (with ai-core source)

```bash
# Install ai-core locally first
cd ../ai-core
pip install -e .

# Then run ai-engine
cd ../ai-engine
pip install -e ".[local]"
python -m uvicorn app.main:app --reload --port 8000
```

### Production (ai-core from GitHub)

```bash
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Docker

```bash
docker build -t ai-engine .
docker run -p 8000:8000 -e OPENAI_API_KEY=sk-xxx ai-engine
```

## API Endpoints

### Health Check

```bash
curl http://localhost:8000/health
```

### Content Classification

```bash
curl -X POST http://localhost:8000/content/classify \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com/blog/how-to-use-ai",
    "title": "How to Use AI",
    "text": "This is a guide to using AI in your projects..."
  }'
```

Response:
```json
{
  "mainType": "blog",
  "contentSubtype": "tutorial",
  "contentTypeConfidence": 0.88,
  "reasoning": "URL pattern matches blog content"
}
```

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | OpenAI API key for LLM fallback | Yes |
| `PORT` | Server port (default: 8000) | No |

## Deploy to Render

1. Connect this repo to Render
2. Set environment variables (OPENAI_API_KEY)
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
