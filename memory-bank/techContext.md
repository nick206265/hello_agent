# Technical Context: Hello Agent Development Environment

## Technology Stack

The Hello Agent project utilizes a Python-based web framework stack suitable for API development and documentation management:

- **FastAPI** (0.68.2): High-performance web framework for building APIs with Python 3.7+ based on standard Python type hints
- **Uvicorn** (0.15.0): Lightning-fast ASGI server implementation, using uvloop and httptools
- **Pydantic** (1.10.26): Data validation and settings management using Python type annotations
- **Starlette** (0.14.2): Lightweight ASGI framework/toolkit for asynchronous web services

## Development Environment

- **Operating System**: Windows 10 with MSYS2 environment
- **Python Version**: System Python with externally managed environment constraints
- **Package Management**: pip with user-local installation due to system restrictions
- **Shell**: Windows Command Prompt (cmd.exe) as default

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

### File Structure
```
hello_agent/
├── app/                 # Main application code
│   ├── __init__.py      # Package initializer
│   ├── main.py         # Application entry point
│   └── api/            # API route handlers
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

## Tool Usage Patterns

- **git**: Version control and repository management
- **python**: Primary development language and runtime
- **pip**: Package installation with user-local scope
- **curl**: HTTP client for testing API endpoints
- **code**: Visual Studio Code integration

## Development Workflow

1. Initialize session by reading all memory bank files
2. Assess current project state and recent changes
3. Execute development tasks with systematic documentation updates
4. Maintain explicit connection between code changes and documentation
5. Commit changes with clear, descriptive messages linking to memory bank updates