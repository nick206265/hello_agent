# System Patterns: Hello Agent Architecture

## System Architecture Overview

The Hello Agent system follows a layered architecture pattern that separates concerns between documentation management, business logic, and infrastructure components.

## Key Technical Decisions

1. **File-Based Storage**: Using Markdown files in a structured directory rather than databases for maximum portability and transparency
2. **Hierarchical Documentation**: Six-tier documentation system with clear dependencies and relationships
3. **Session Initialization Protocol**: Mandatory reading of all memory bank files at session start
4. **Explicit Update Mechanism**: User-triggered updates rather than automatic synchronization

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

## Component Relationships

```
memory-bank/
├── projectbrief.md      # Foundation (informs all others)
├── productContext.md    # Business context
├── activeContext.md     # Current work focus
├── systemPatterns.md    # Technical architecture
├── techContext.md       # Development environment
└── progress.md          # Implementation status
```

## Critical Implementation Paths

1. **Documentation Consistency**: Ensuring all files remain synchronized and accurate
2. **Update Propagation**: Managing when and how documentation changes spread
3. **Session Initialization**: Reliable loading of all memory bank content
4. **Knowledge Capture**: Systematic extraction of transient knowledge into persistent form

## Quality Assurance Patterns

- Cross-referencing between documentation files
- Regular validation of file existence and content structure
- Explicit dependency tracking between documents
- Automated consistency checking where possible