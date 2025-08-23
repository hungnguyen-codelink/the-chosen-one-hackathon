# The Chosen One Hackathon

A FastAPI application that provides AI-powered daily training suggestions using LangChain and LangGraph agents.

## Features

- Daily training suggestion API powered by AI agents
- Integration with OpenAI GPT models
- LangSmith tracing for monitoring and debugging
- Built with FastAPI for high-performance API endpoints

## Prerequisites

- Python 3.11 or higher
- [uv](https://docs.astral.sh/uv/) package manager
- OpenAI API key
- LangSmith API key (optional, for tracing)

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd the-chosen-one-hackathon
   ```

2. **Install dependencies using uv:**
   ```bash
   uv sync
   ```

3. **Set up environment variables:**
   
   Create a `.env` file in the project root with the following variables:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   LANGSMITH_API_KEY=your_langsmith_api_key_here
   LANGSMITH_PROJECT=the-chosen-one-hackathon
   LANGSMITH_TRACING=true
   MODEL=gpt-4.1
   API_HOST=0.0.0.0
   API_PORT=8000
   ```

   **Required:**
   - `OPENAI_API_KEY`: Your OpenAI API key for GPT model access

   **Optional:**
   - `LANGSMITH_API_KEY`: For LangSmith tracing (recommended for debugging)
   - `LANGSMITH_PROJECT`: Project name in LangSmith
   - `LANGSMITH_TRACING`: Enable/disable tracing (default: true)
   - `MODEL`: OpenAI model to use (default: gpt-4o-mini)
   - `API_HOST`: Server host (default: 0.0.0.0)
   - `API_PORT`: Server port (default: 8000)

## Running the Application

Start the FastAPI server using uv:

```bash
uv run -m src.main
```

The API will be available at:
- **Local:** http://localhost:8000
- **Network:** http://0.0.0.0:8000 (accessible from other devices on your network)

### Interactive API Documentation

Once the server is running, you can access:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## API Endpoints

### POST `/daily-training-suggestion`

Generate AI-powered daily training suggestions based on historical training data.

**Request Body:**
```json
{
  "today_date": "2024-01-15"
}
```

**Response:**
Returns a daily training suggestion response with AI-generated recommendations.

**Example using curl:**
```bash
curl -X POST "http://localhost:8000/daily-training-suggestion" \
     -H "Content-Type: application/json" \
     -d '{"today_date": "2024-01-15"}'
```

## Development

### Project Structure

```
src/
├── api/           # FastAPI routes and endpoints
├── core/          # Core application logic
│   ├── prompts/   # AI agent prompts
│   ├── tools/     # Agent tools and utilities
│   └── settings.py # Application configuration
├── schemas/       # Pydantic models for API
└── main.py        # Application entry point
```

### Running in Development Mode

The application runs with auto-reload enabled by default, so changes to the code will automatically restart the server.

### Dependencies

Key dependencies managed by uv:
- **FastAPI**: Modern web framework for APIs
- **LangChain & LangGraph**: AI agent framework
- **OpenAI**: GPT model integration
- **LangSmith**: Tracing and monitoring
- **Uvicorn**: ASGI server
- **Pydantic**: Data validation and settings

## Troubleshooting

1. **Import errors**: Ensure you're running the command from the project root directory
2. **Missing dependencies**: Run `uv sync` to install all required packages
3. **API key errors**: Verify your `.env` file contains valid API keys
4. **Port conflicts**: Change the `API_PORT` in your `.env` file if port 8000 is in use

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test your changes
5. Submit a pull request
