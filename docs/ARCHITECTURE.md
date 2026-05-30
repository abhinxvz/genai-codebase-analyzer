# System Architecture

## Overview

The GenAI-Powered Codebase Analysis Pipeline is designed as a modular, extensible system that leverages Large Language Models to understand and analyze code at scale.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         User Interface                           │
│                    (CLI / API / Web Interface)                   │
└────────────────────────────┬────────────────────────────────────┘
                             │
┌────────────────────────────▼────────────────────────────────────┐
│                      Orchestration Layer                         │
│                         (main.py)                                │
└─────┬──────────┬──────────┬──────────┬──────────┬──────────────┘
      │          │          │          │          │
      ▼          ▼          ▼          ▼          ▼
┌─────────┐ ┌─────────┐ ┌─────────┐ ┌──────────┐ ┌──────────┐
│ Parsers │ │Analyzers│ │ Agents  │ │Visualizer│ │ Reporter │
└─────────┘ └─────────┘ └─────────┘ └──────────┘ └──────────┘
      │          │          │          │          │
      └──────────┴──────────┴──────────┴──────────┘
                             │
                             ▼
                    ┌────────────────┐
                    │   LLM APIs     │
                    │ (OpenAI/Claude)│
                    └────────────────┘
```

## Components

### 1. Parsers (`src/parsers/`)

**Purpose**: Parse source code and extract syntactic information

**Key Classes**:
- `CodebaseParser`: Multi-language parser using Tree-sitter
  - Supports C, C++, Java
  - Extracts functions, classes, imports, includes
  - Builds initial AST representation

**Technologies**:
- Tree-sitter for fast, incremental parsing
- Language-specific grammars

### 2. Analyzers (`src/analyzers/`)

**Purpose**: Perform static analysis on parsed code

**Key Classes**:
- `ASTAnalyzer`: Analyzes Abstract Syntax Trees
  - Extracts semantic information
  - Calculates complexity metrics
  - Builds call graphs and symbol tables
  
- `DependencyAnalyzer`: Analyzes code dependencies
  - Builds dependency graphs
  - Detects circular dependencies
  - Calculates coupling metrics

**Metrics Calculated**:
- Cyclomatic complexity
- Maintainability index
- Afferent/Efferent coupling
- Instability metrics

### 3. AI Agents (`src/agents/`)

**Purpose**: Use LLMs for intelligent code understanding

**Key Classes**:
- `ArchitectureAgent`: Understands system architecture
  - Identifies architectural patterns
  - Extracts components and layers
  - Derives domain models
  - Generates recommendations
  
- `DefectDetectionAgent`: Detects defects and anti-patterns
  - Simulates execution paths
  - Identifies security vulnerabilities
  - Detects code smells
  - Finds architectural anti-patterns

**AI Capabilities**:
- Pattern recognition
- Semantic understanding
- Context-aware analysis
- Natural language explanations

### 4. Visualizers (`src/visualizers/`)

**Purpose**: Generate visual representations

**Key Classes**:
- `DiagramGenerator`: Creates diagrams and graphs
  - Architecture diagrams
  - Dependency graphs
  - Domain models
  - Supports Mermaid, Graphviz, JSON formats

### 5. Reporters (`src/reporters/`)

**Purpose**: Generate structured reports

**Key Classes**:
- `ReportGenerator`: Creates analysis reports
  - JSON format for programmatic access
  - HTML format for web viewing
  - Markdown format for documentation
  - Comprehensive and defect-specific reports

### 6. Utilities (`src/utils/`)

**Support Components**:
- `LLMClient`: Abstraction for LLM APIs
  - Supports OpenAI and Anthropic
  - Handles API calls and errors
  - Provides fallback mechanisms
  
- `Logger`: Centralized logging

## Data Flow

1. **Input**: User provides codebase path and language
2. **Parsing**: CodebaseParser extracts syntactic information
3. **Analysis**: Analyzers compute metrics and relationships
4. **AI Processing**: Agents use LLMs for deep understanding
5. **Visualization**: DiagramGenerator creates visual outputs
6. **Reporting**: ReportGenerator produces structured reports
7. **Output**: Results saved to output directory

## Design Patterns

### Strategy Pattern
- Different parsers for different languages
- Multiple report formats
- Pluggable LLM providers

### Factory Pattern
- Parser creation based on language
- Report generator based on format

### Observer Pattern
- Logging throughout the pipeline
- Progress tracking

### Template Method
- Common analysis workflow
- Extensible agent behaviors

## Extensibility

### Adding New Languages
1. Add language grammar to Tree-sitter
2. Update `CodebaseParser.LANGUAGE_EXTENSIONS`
3. Implement language-specific extraction methods

### Adding New Agents
1. Create new agent class in `src/agents/`
2. Implement analysis methods
3. Integrate with orchestration layer

### Adding New Metrics
1. Add metric calculation to appropriate analyzer
2. Update report templates
3. Add visualization if needed

### Adding New LLM Providers
1. Update `LLMClient` with new provider
2. Add API key configuration
3. Implement provider-specific API calls

## Performance Considerations

- **Parallel Processing**: Analyze multiple files concurrently
- **Caching**: Cache parsed results for repeated analysis
- **Streaming**: Process large files in chunks
- **Lazy Loading**: Load only necessary data
- **Batch API Calls**: Minimize LLM API calls

## Security Considerations

- **API Key Management**: Store keys in environment variables
- **Input Validation**: Sanitize file paths and inputs
- **Sandboxing**: Isolate code execution
- **Rate Limiting**: Respect API rate limits
- **Data Privacy**: Don't send sensitive code to external APIs without consent

## Scalability

- **Horizontal Scaling**: Distribute analysis across multiple machines
- **Vertical Scaling**: Optimize memory usage for large codebases
- **Cloud Deployment**: Deploy as microservices
- **Queue-based Processing**: Use message queues for async processing

## Future Enhancements

1. **Real-time Analysis**: Watch mode for continuous analysis
2. **IDE Integration**: Plugins for VS Code, IntelliJ
3. **Web Interface**: Browser-based UI
4. **Custom Rules**: User-defined detection rules
5. **Machine Learning**: Train custom models on codebase patterns
6. **Incremental Analysis**: Analyze only changed files
7. **Multi-language Projects**: Analyze polyglot codebases
8. **Remediation Suggestions**: Auto-generate fixes
