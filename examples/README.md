# Examples

This directory contains example scripts and sample codebases for testing the analyzer.

## Example Scripts

### sample_analysis.py

Complete example demonstrating the full analysis pipeline.

**Usage**:
```bash
python examples/sample_analysis.py /path/to/codebase cpp
```

**What it does**:
1. Parses the codebase
2. Analyzes AST and dependencies
3. Runs AI agents for architecture and defect detection
4. Generates visualizations
5. Creates comprehensive reports

## Sample Codebase

The `sample_codebase/` directory contains intentionally flawed C++ code for testing:

### calculator.cpp
- Basic calculator class
- **Defects**: Division by zero vulnerability, high complexity function

### utils.cpp
- Utility functions
- **Defects**: 
  - Buffer overflow risk (strcpy)
  - Magic numbers
  - Duplicate code
  - Long methods

## Running Examples

### Test on Sample Codebase

```bash
# Analyze the sample codebase
python src/main.py analyze --path examples/sample_codebase --language cpp

# View results
cd outputs
# Open analysis_report.html in browser
```

### Expected Results

The analyzer should detect:
- 2 C++ files
- Multiple functions and classes
- Security vulnerabilities (buffer overflow)
- Code smells (magic numbers, duplicate code)
- High complexity in `complexFunction`
- Maintainability issues

### Custom Analysis Script

Create your own analysis script:

```python
from src.parsers.code_parser import CodebaseParser
from src.analyzers.ast_analyzer import ASTAnalyzer

# Parse
parser = CodebaseParser(language='cpp')
data = parser.parse_directory('examples/sample_codebase')

# Analyze
analyzer = ASTAnalyzer()
results = analyzer.analyze(data)

# Print results
print(f"Files: {results['total_files']}")
print(f"Functions: {results['total_functions']}")
print(f"Avg Complexity: {results['complexity_metrics']['average_complexity']:.2f}")
```

## More Examples

### Analyze Only Specific Files

```python
from src.parsers.code_parser import CodebaseParser

parser = CodebaseParser(language='cpp')
file_data = parser.parse_file('examples/sample_codebase/calculator.cpp')

print(f"Functions found: {len(file_data['functions'])}")
for func in file_data['functions']:
    print(f"  - {func['name']} at line {func['line']}")
```

### Generate Only Dependency Graph

```python
from src.parsers.code_parser import CodebaseParser
from src.analyzers.dependency_analyzer import DependencyAnalyzer
from src.visualizers.diagram_generator import DiagramGenerator

parser = CodebaseParser(language='cpp')
data = parser.parse_directory('examples/sample_codebase')

analyzer = DependencyAnalyzer()
deps = analyzer.analyze(data)

visualizer = DiagramGenerator(output_dir='outputs')
visualizer.generate_dependency_graph(deps)
```

### Custom Defect Detection

```python
from src.parsers.code_parser import CodebaseParser
from src.analyzers.ast_analyzer import ASTAnalyzer
from src.agents.defect_detection_agent import DefectDetectionAgent

parser = CodebaseParser(language='cpp')
data = parser.parse_directory('examples/sample_codebase')

ast_analyzer = ASTAnalyzer()
ast_results = ast_analyzer.analyze(data)

agent = DefectDetectionAgent()
defects = agent.detect(data, ast_results, {})

# Filter by severity
critical = [d for d in defects if d['severity'] == 'CRITICAL']
print(f"Critical defects: {len(critical)}")
```

## Tips

1. **Start with sample_codebase**: Test the analyzer on the provided sample code first
2. **Modify sample code**: Add your own defects to test detection capabilities
3. **Create test cases**: Use sample_codebase as a template for unit tests
4. **Experiment with scripts**: Modify sample_analysis.py for your needs

## Adding Your Own Examples

1. Create a new directory under `examples/`
2. Add your sample code
3. Create a README explaining the example
4. Test with the analyzer
5. Document expected results

## Troubleshooting

### "No files found"
- Check the path is correct
- Ensure files have correct extensions (.cpp, .c, .java)

### "No defects detected"
- The sample code intentionally has defects
- Check if the analyzer is running correctly
- Review configuration in config/analyzer_config.yaml

### "LLM features not working"
- Add API key to .env file
- Or continue with rule-based analysis

## Next Steps

After running the examples:
1. Review the generated reports in `outputs/`
2. Try analyzing your own codebase
3. Customize the configuration
4. Explore the API for programmatic usage
