# Quantum Classical Hybrid NAS

A Search optimizer targeting optimal variational quantum-classical architectures.

## Usage
```bash
python examples/search_circuits.py
```


## FastAPI API Service
The project includes a FastAPI server wrapper. 

### Running the API
```bash
uvicorn src.api:app --host 0.0.0.0 --port 8000
```
- **Interactive docs**: Navigate to `/docs` for swagger documentation.
- **POST `/search`**: Seek optimal topology designs for hybrid networks.
