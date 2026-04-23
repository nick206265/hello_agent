# Simple Python Server

A simple Python server built with FastAPI and Uvicorn following clean architecture principles.

## Features
- FastAPI for modern, fast web applications
- Uvicorn as the ASGI server
- Automatic Swagger UI documentation
- Clean architecture with separation of concerns
- Sample REST endpoints
- Debug configuration for VS Code

## Project Structure
```
simple-python-server/
├── app/                 # Main application package
│   ├── __init__.py      # Package initializer
│   ├── main.py          # Application entry point
│   └── api/             # API routes and models
│       ├── __init__.py  # API package initializer
│       └── routes.py    # API route definitions
├── start_server.py      # Server startup script
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
└── .vscode/             # VS Code configuration
    └── launch.json      # Debug configurations
```

## Installation

1. Clone or create the project directory
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Server

#### Method 1: Using the startup script (Recommended)
```bash
python start_server.py
```

#### Method 2: Direct Uvicorn command
```bash
uvicorn app.main:app --reload
```

The server will start on `http://localhost:8000` by default.

### Accessing the API Documentation

Once the server is running, you can access:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Sample Endpoints

1. `GET /` - Root endpoint returning a welcome message
2. `GET /api/` - API root endpoint
3. `POST /api/items/` - Create a new item
4. `GET /api/items/` - Get all items

## Debugging in VS Code

This project includes a debug configuration for VS Code:
1. Open the project in VS Code
2. Set breakpoints in your code
3. Press F5 or go to Run > Start Debugging
4. Select "Python: FastAPI" configuration

## Development

The server runs with auto-reload enabled, so any changes to the code will automatically restart the server.