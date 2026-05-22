# System Patterns: Hello Agent Architecture

## System Architecture Overview

The Hello Agent system follows a layered architecture pattern that separates concerns between documentation management, business logic, and infrastructure components. The current project is a FastAPI-based questionnaire API with HTML frontend implementations.

## Key Technical Decisions

1. **File-Based Storage**: Using Markdown files in a structured directory rather than databases for maximum portability and transparency
2. **Hierarchical Documentation**: Six-tier documentation system with clear dependencies and relationships
3. **Session Initialization Protocol**: Mandatory reading of all memory bank files at session start
4. **Explicit Update Mechanism**: User-triggered updates rather than automatic synchronization
5. **Multi-Framework Frontend**: HTML frontend implementations in pure HTML, React, and Vue frameworks
6. **In-Memory Storage**: Non-persistent answer storage using Python list data structure

## Design Patterns in Use

### Documentation Hierarchy Pattern
- Foundation documents (projectbrief.md) inform all other documentation
- Contextual documents (productContext.md, activeContext.md) provide business and current state context
- Technical documents (systemPatterns.md, techContext.md) capture implementation details
- Progress tracking (progress.md) maintains development state awareness

### Session Continuity Pattern
- Complete memory reset simulation forces reliance on persistent documentation
- Structured file system acts as institutional memory
- Explicit initialization protocol ensures consistency
- Version-controlled documentation enables audit trail

### API Design Pattern
- RESTful API endpoints for questionnaire operations
- JSON data exchange format
- CORS middleware for cross-origin requests
- In-memory data storage with simple list structure

### Frontend Architecture Pattern
- Multiple framework implementations sharing same API
- Pure HTML implementation with vanilla JavaScript
- Framework-specific implementations (React, Vue)
- Consistent API consumption across all frontends

## Component Relationships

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

## Critical Implementation Paths

1. **Documentation Consistency**: Ensuring all files remain synchronized and accurate
2. **Update Propagation**: Managing when and how documentation changes spread
3. **Session Initialization**: Reliable loading of all memory bank content
4. **Knowledge Capture**: Systematic extraction of transient knowledge into persistent form
5. **API Endpoint Management**: Maintaining consistent and reliable API endpoints
6. **Frontend Framework Support**: Ensuring compatibility across multiple frontend implementations

## Quality Assurance Patterns

- Cross-referencing between documentation files
- Regular validation of file existence and content structure
- Explicit dependency tracking between documents
- Automated consistency checking where possible
- API endpoint testing and validation
