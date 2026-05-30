# GenAI-Powered Codebase Analysis Pipeline

An intelligent system that leverages Large Language Models (LLMs) to automatically analyze C/C++ and Java codebases, generating architecture diagrams, dependency graphs, and identifying potential defects and anti-patterns.

## Features

- **Automated Architecture Discovery**: Derives system architecture diagrams from source code
- **Dependency Graph Generation**: Creates module and component dependency visualizations
- **Domain Model Extraction**: Identifies and maps domain entities and relationships
- **AI-Powered Defect Detection**: Simulates execution paths to find architectural defects and anti-patterns
- **Risk Assessment**: Identifies high-risk code regions with detailed analysis
- **Structured Reporting**: Generates comprehensive defect and improvement reports

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Analysis Pipeline                         │
├─────────────────────────────────────────────────────────────┤
│  Code Parser → AST Analyzer → LLM Agent → Report Generator  │
└─────────────────────────────────────────────────────────────┘
```

## Project Structure

```
codebase-analyzer/
├── src/
│   ├── parsers/           # Language-specific code parsers
│   ├── analyzers/         # AST and semantic analyzers
│   ├── agents/            # AI agent orchestration
│   ├── visualizers/       # Diagram and graph generators
│   └── reporters/         # Report generation modules
├── config/                # Configuration files
├── tests/                 # Test suites
├── examples/              # Example codebases for testing
└── outputs/               # Generated reports and diagrams
```

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd codebase-analyzer

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Basic Analysis

```bash
python src/main.py analyze --path /path/to/codebase --language cpp
```

### Generate Architecture Diagram

```bash
python src/main.py visualize --path /path/to/codebase --output architecture.png
```

### Run Defect Detection

```bash
python src/main.py detect-defects --path /path/to/codebase --report-format json
```

## Configuration

Edit `config/analyzer_config.yaml` to customize:
- LLM model selection and parameters
- Analysis depth and scope
- Defect detection rules
- Report formatting options

## Technologies

- **Python 3.9+**: Core implementation language
- **Tree-sitter**: Fast, incremental parsing for C/C++/Java
- **LangChain**: LLM orchestration and agent framework
- **OpenAI/Anthropic APIs**: Code understanding and analysis
- **NetworkX**: Dependency graph analysis
- **Graphviz/Mermaid**: Diagram generation
- **Pandas**: Data processing and reporting

## Key Components

### 1. Code Parsers
- Multi-language AST parsing (C, C++, Java)
- Symbol table extraction
- Call graph construction

### 2. AI Agents
- Architecture understanding agent
- Execution path simulation agent
- Anti-pattern detection agent
- Code quality assessment agent

### 3. Analysis Modules
- Static code analysis
- Dependency resolution
- Complexity metrics
- Security vulnerability scanning

### 4. Visualization
- System architecture diagrams
- Module dependency graphs
- Class hierarchy diagrams
- Execution flow charts

## Output Examples

The pipeline generates:
- **Architecture Diagrams**: High-level system structure
- **Dependency Graphs**: Module and component relationships
- **Domain Models**: Entity-relationship diagrams
- **Defect Reports**: Structured JSON/HTML reports with severity levels
- **Improvement Recommendations**: AI-generated suggestions

## License

MIT License

## Contributing

Contributions welcome! Please read CONTRIBUTING.md for guidelines.
