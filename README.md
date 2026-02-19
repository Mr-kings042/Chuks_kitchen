# Chuks Kitchen Backend

This is the backend system for Chuks Kitchen, a digital food ordering platform. The backend is built using FastAPI and is designed to handle user registration, food browsing, cart management, and order processing.

## Project Structure

```
project_root/
├── app/
│   ├── api/                # API routes
│   │   ├── v1/            # Versioned API routes
│   │   └── dependencies/  # Dependency injection
│   ├── core/               # Core application logic
│   ├── models/             # Database models
│   ├── schemas/            # Pydantic schemas
│   ├── services/           # Business logic
│   ├── db/                 # Database setup and utilities
│   └── main.py             # FastAPI application entry point
├── tests/                  # Test cases
├── .env                    # Environment variables
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

## Getting Started

### Prerequisites
- Python 3.9+
- pip

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Mr-kings042/Chuks_kitchen.git
   ```
2. Navigate to the project directory:
   ```bash
   cd Project_One
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application
1. Start the FastAPI server:
   ```bash
   uvicorn app.main:app --reload
   ```
2. Open your browser and navigate to:
   - API Docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
   - Redoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

### Testing
Run the test suite:
```bash
pytest
```

## Features
- User registration and verification
- Food browsing
- Cart management
- Order processing

## Contributing
Contributions are welcome! Please fork the repository and submit a pull request.

## License
This project is licensed under the MIT License.
