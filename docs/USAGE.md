# Usage Guide

## Installation

### Prerequisites
- Python 3.9 or higher
- pip package manager
- Git

### Install from Source

```bash
# Clone the repository
git clone https://github.com/yourusername/genai-codebase-analyzer.git
cd genai-codebase-analyzer

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

### Configuration

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your API keys:
```bash
OPENAI_API_KEY=sk-your-key-here
# or
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

3. (Optional) Customize `config/analyzer_config.yaml`

## Command Line Interface

### Basic Analysis

Analyze a complete codebase:

```bash
python src/main.py analyze --path /path/to/codebase --language cpp
```

Options:
- `--path`: Path to codebase (required)
- `--language`: Programming language: c, cpp, or java (required)
- `--output-dir`: Output directory (default: outputs)
- `--config`: Configuration file (default: config/analyzer_config.yaml)

### Generate Architecture Diagram

Generate only the architecture diagram:

```bash
python src/main.py visualize --path /path/to/codebase --language java --output outputs/arch.png
```

Options:
- `--path`: Path to codebase (required)
- `--language`: Programming language (required)
- `--output`: Output file path (default: outputs/architecture.png)

### Defect Detection

Run only defect detection:

```bash
python src/main.py detect-defects --path /path/to/codebase --language cpp --report-format html
```

Options:
- `--path`: Path to codebase (required)
- `--language`: Programming language (required)
- `--report-format`: Report format: json, html, or markdown (default: json)
- `--output-dir`: Output directory (default: outputs)

## Programmatic Usage

### Basic Example

```python
from src.parsers.code_parser import CodebaseParser
from src.analyzers.ast_analyzer import ASTAnalyzer
from src.agents.architecture_agent import ArchitectureAgent

# Parse codebase
parser = CodebaseParser(language='cpp')
parsed_data = parser.parse_directory('/path/to/codebase')

# Analyze AST
analyzer = ASTAnalyzer()
ast_results = analyzer.analyze(parsed_data)

# Run architecture agent
agent = ArchitectureAgent()
architecture = agent.analyze(parsed_data, ast_results, {})

print(f"Found {len(architecture['components'])} components")
```

### Complete Analysis Pipeline

```python
from src.parsers.code_parser import CodebaseParser
from src.analyzers.ast_analyzer import ASTAnalyzer
from src.analyzers.dependency_analyzer import DependencyAnalyzer
from src.agents.architecture_agent import ArchitectureAgent
from src.agents.defect_detection_agent import DefectDetectionAgent
from src.visualizers.diagram_generator import DiagramGenerator
from src.reporters.report_generator import ReportGenerator

# Parse
parser = CodebaseParser(language='java')
parsed_data = parser.parse_directory('/path/to/codebase')

# Analyze
ast_analyzer = ASTAnalyzer()
ast_results = ast_analyzer.analyze(parsed_data)

dep_analyzer = DependencyAnalyzer()
dependencies = dep_analyzer.analyze(parsed_data)

# AI Agents
arch_agent = ArchitectureAgent()
architecture = arch_agent.analyze(parsed_data, ast_results, dependencies)

defect_agent = DefectDetectionAgent()
defects = defect_agent.detect(parsed_data, ast_results, architecture)

# Visualize
visualizer = DiagramGenerator(output_dir='outputs')
visualizer.generate_architecture_diagram(architecture)
visualizer.generate_dependency_graph(dependencies)

# Report
reporter = ReportGenerator(output_dir='outputs')
reporter.generate_comprehensive_report(
    architecture=architecture,
    dependencies=dependencies,
    defects=defects,
    ast_results=ast_results
)
```

### Custom Analysis

```python
from src.parsers.code_parser import CodebaseParser

# Parse specific files
parser = CodebaseParser(language='cpp')
file_data = parser.parse_file('/path/to/file.cpp')

print(f"Functions: {len(file_data['functions'])}")
print(f"Classes: {len(file_data['classes'])}")

# Access parsed information
for func in file_data['functions']:
    print(f"Function: {func['name']} at line {func['line']}")
```

## Output Files

After running analysis, the following files are generated in the output directory:

### Reports
- `analysis_report.json` - Complete analysis in JSON format
- `analysis_report.html` - Interactive HTML report
- `analysis_report.md` - Markdown documentation
- `defects.json` - Defect list in JSON
- `defects.html` - Defect report in HTML
- `defects.md` - Defect report in Markdown

### Diagrams
- `architecture.mmd` - Architecture diagram (Mermaid format)
- `architecture.png` - Architecture diagram (PNG, if Graphviz available)
- `dependencies.mmd` - Dependency graph (Mermaid format)
- `dependencies.json` - Dependency graph data (JSON)
- `domain_model.mmd` - Domain model diagram (Mermaid format)

## Configuration

### Analyzer Configuration

Edit `config/analyzer_config.yaml`:

```yaml
llm:
  provider: openai  # or anthropic
  model: gpt-4
  temperature: 0.7

analysis:
  max_files: 1000
  complexity:
    high_threshold: 50

defect_detection:
  min_severity: LOW
  categories:
    security: true
    performance: true
```

### Environment Variables

Set in `.env` file:

```bash
# Required for AI features
OPENAI_API_KEY=your-key
# or
ANTHROPIC_API_KEY=your-key

# Optional
LOG_LEVEL=INFO
OUTPUT_DIR=outputs
```

## Examples

### Analyze a C++ Project

```bash
python src/main.py analyze --path ~/projects/my-cpp-app --language cpp
```

### Analyze a Java Project with Custom Output

```bash
python src/main.py analyze \
  --path ~/projects/my-java-app \
  --language java \
  --output-dir ./analysis-results
```

### Generate Only Dependency Graph

```bash
python src/main.py visualize \
  --path ~/projects/my-app \
  --language cpp \
  --output dependency-graph.png
```

### Detect Security Issues

```bash
python src/main.py detect-defects \
  --path ~/projects/my-app \
  --language c \
  --report-format html
```

## Interpreting Results

### Architecture Report

The architecture report identifies:
- **Components**: Logical modules in your system
- **Patterns**: Architectural patterns (MVC, Layered, etc.)
- **Layers**: Presentation, Business, Data layers
- **Domain Model**: Key entities and relationships

### Defect Report

Defects are categorized by:
- **Severity**: CRITICAL, HIGH, MEDIUM, LOW, INFO
- **Type**: Specific defect type (e.g., SQL_INJECTION, HIGH_COMPLEXITY)
- **Category**: security, maintainability, performance, etc.

Each defect includes:
- File and line number
- Description of the issue
- Recommendation for fixing

### Metrics

Key metrics include:
- **Cyclomatic Complexity**: Measure of code complexity
- **Maintainability Index**: 0-100 score (higher is better)
- **Coupling Metrics**: Afferent/Efferent coupling
- **Instability**: Measure of component stability

## Troubleshooting

### Tree-sitter Not Found

If you get Tree-sitter errors:
```bash
pip install tree-sitter tree-sitter-cpp tree-sitter-java tree-sitter-c
```

### LLM API Errors

If AI features fail:
1. Check your API key in `.env`
2. Verify API key has sufficient credits
3. Check internet connection
4. The tool will fall back to rule-based analysis

### Memory Issues

For large codebases:
1. Increase `max_files` limit in config
2. Analyze subdirectories separately
3. Use more powerful hardware

### No Diagrams Generated

If PNG diagrams aren't created:
1. Install Graphviz: `pip install graphviz`
2. Install system Graphviz: `apt-get install graphviz` (Linux) or `brew install graphviz` (Mac)
3. Mermaid diagrams (.mmd files) are always generated

## Best Practices

1. **Start Small**: Test on a small codebase first
2. **Review Configuration**: Customize thresholds for your needs
3. **Iterative Analysis**: Run multiple times as you fix issues
4. **Combine with CI/CD**: Integrate into your pipeline
5. **Regular Scans**: Run periodically to catch new issues
6. **Team Review**: Discuss findings with your team

## Getting Help

- Check the [Architecture Documentation](ARCHITECTURE.md)
- Review [Contributing Guidelines](../CONTRIBUTING.md)
- Open an issue on GitHub
- Check example scripts in `examples/`
