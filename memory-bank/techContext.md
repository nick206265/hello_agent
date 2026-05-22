# Technical Context: Hello Agent Development Environment

## Technology Stack

The Hello Agent project utilizes a Python-based web framework stack suitable for API development and documentation management:

- **FastAPI** (0.68.2): High-performance web framework for building APIs with Python 3.7+ based on standard Python type hints
- **Uvicorn** (0.15.0): Lightning-fast ASGI server implementation, using uvloop and httptools
- **Pydantic** (1.10.26): Data validation and settings management using Python type annotations
- **Starlette** (0.14.2): Lightweight ASGI framework/toolkit for asynchronous web services
- **Python**: Primary development language (version managed by MSYS2 environment)

## Development Environment

- **Operating System**: Windows 10 with MSYS2 environment
- **Python Version**: System Python with externally managed environment constraints
- **Package Management**: pip with user-local installation due to system restrictions
- **Shell**: Windows Command Prompt (cmd.exe) as default, MSYS2 bash available
- **Working Directory**: d:/Soft/msys2/home/user/develop/hello_agent

## Development Setup

### Dependency Installation
```bash
python -m pip install --user -r requirements.txt
```

### Environment Constraints
- Cannot modify system-wide Python packages directly
- Must use user-local installations or virtual environments
- Virtual environment creation successful but activation requires specific path handling
- MSYS2 package manager (pacman) available for system-level packages
- Operations constrained to specific working directory

### File Structure
```
hello_agent/
├── app/                 # Main application code
│   ├── __init__.py      # Package initializer
│   ├── main.py         # Application entry point
│   └── api/            # API route handlers
│       ├── __init__.py  # API package initializer
│       └── routes.py    # API route definitions
├── frontend/            # Frontend implementations
│   ├── pure-html/       # Pure HTML implementation
│   ├── react/           # React implementation
│   └── vue/             # Vue implementation
├── memory-bank/         # Persistent documentation system
├── requirements.txt     # Python dependencies
├── start_server.py      # Server startup script
└── README.md           # Project documentation
```

## Technical Constraints

1. **Externally Managed Environment**: Python installation managed by OS distribution requiring special package installation handling
2. **Path Limitations**: Must operate from specific working directory (d:/Soft/msys2/home/user/develop/hello_agent)
3. **Permission Restrictions**: Limited ability to modify system-level configurations
4. **Shell Compatibility**: Commands must be compatible with Windows cmd.exe
5. **Non-Persistent Storage**: Answers stored in memory only, not persisted between server restarts

## Tool Usage Patterns

- **git**: Version control and repository management
- **python**: Primary development language and runtime
- **pip**: Package installation with user-local scope
- **curl**: HTTP client for testing API endpoints
- **code**: Visual Studio Code integration
- **uvicorn**: ASGI server for running FastAPI applications

## Development Workflow

1. Initialize session by reading all memory bank files
2. Assess current project state and recent changes
3. Execute development tasks with systematic documentation updates
4. Maintain explicit connection between code changes and documentation
5. Test API endpoints and frontend functionality
6. Commit changes with clear, descriptive messages linking to memory bank updates

## Project Specific Details

### API Endpoints
- **GET /questions**: Retrieve questionnaire questions
- **POST /answers**: Submit questionnaire answers
- **GET /answers**: Retrieve submitted answers

### Frontend Details
- **Pure HTML**: Vanilla JavaScript implementation with fetch API
- **React**: Component-based implementation (files present but not yet implemented)
- **Vue**: Component-based implementation (files present but not yet implemented)
- **API Base URL**: http://localhost:8000 for all frontend implementations

### Server Configuration
- **Port**: 8000
- **Host**: localhost (development)
- **Framework**: FastAPI with Uvicorn ASGI server
