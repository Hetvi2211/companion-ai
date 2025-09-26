# CompanionAI
> AI-Powered Appliance Troubleshooting Assistant

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

CompanionAI is an intelligent appliance troubleshooting assistant that provides instant, safety-first guidance using official manufacturer manuals. Built with advanced RAG (Retrieval-Augmented Generation) technology and designed for production deployment.

## Key Features

- ** Safety-First AI**: Automatically detects emergency situations (gas leaks, electrical hazards)
- ** Instant Responses**: <2 second average response time with 95% safety detection accuracy
- ** Official Manual Integration**: Citation-backed answers from manufacturer documentation
- ** Smart Search**: Brand/model-specific guidance with semantic understanding
- ** Production Ready**: Docker deployment with comprehensive API documentation

## Quick Start

### Option 1: Docker (Recommended)
```bash
git clone https://github.com/unnatii14/companion-ai.git
cd companion-ai
docker-compose up
```

### Option 2: Local Setup
```bash
git clone https://github.com/unnatii14/companion-ai.git
cd companion-ai
pip install -r requirements.txt

# Start backend
python main.py

# Start frontend (new terminal)
streamlit run src/frontend/app.py
```

### Access Points
- **Frontend UI**: http://localhost:8501
- **Backend API**: http://localhost:8002
- **API Documentation**: http://localhost:8002/docs

## Performance Metrics

| Metric | Result |
|--------|--------|
| Response Time | <2s average |
| Safety Detection | 95% accuracy |
| Answer Precision | 80%+ precision@5 |
| Manual Coverage | 5 appliance types, 653 chunks |

## API Usage

### Ask CompanionAI
```bash
curl -X POST "http://localhost:8002/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "My Samsung washer shows error code E3",
    "brand": "Samsung",
    "model": "WF45K6500AV",
    "k": 10
  }'
```

### Health Check
```bash
curl "http://localhost:8002/health"
```

## Architecture

**Technology Stack:**
- **AI/ML**: Sentence Transformers, FAISS, LLM integration
- **Backend**: FastAPI, Python 3.8+
- **Frontend**: Streamlit
- **Search**: Vector embeddings with semantic similarity
- **Safety**: Rule-based + pattern matching
- **Deployment**: Docker, Docker Compose

## Development

### Running Tests
```bash
pytest tests/
```

### Performance Evaluation
```bash
python scripts/evaluate.py
```

### Interactive Demo
```bash
python scripts/demo.py
```

### Adding New Appliances
1. Place PDF manuals in `data_raw/<appliance_type>/`
2. Upload via UI or API
3. System automatically processes and indexes

## Safety Examples

**Emergency Detection:**
```
Query: "I smell gas coming from my oven"
Response: EMERGENCY - Evacuate immediately and contact emergency services
```

**Safe Troubleshooting:**
```
Query: "My Samsung washer shows error code E3"
Response: Step-by-step drainage system troubleshooting with manual citations
```

## Deployment

### Environment Variables
```bash
OPENAI_API_KEY=your_api_key_here  # Optional: for enhanced LLM features
HOST=0.0.0.0                      # API host
PORT=8000                         # API port
```

### Docker Production
```bash
docker-compose -f docker-compose.prod.yml up -d
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: Check the [API Reference](http://localhost:8002/docs) when running locally
- **Issues**: Open an issue on GitHub for bug reports or feature requests
- **Demo**: Run `python main.py` to start the backend server

---

<div align="center">
<em>Built with ❤️ for safer, smarter appliance troubleshooting</em>
</div>