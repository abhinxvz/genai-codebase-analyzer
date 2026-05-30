#!/usr/bin/env python3

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.parsers.code_parser import CodebaseParser
from src.analyzers.ast_analyzer import ASTAnalyzer
from src.analyzers.dependency_analyzer import DependencyAnalyzer
from src.agents.architecture_agent import ArchitectureAgent
from src.agents.defect_detection_agent import DefectDetectionAgent
from src.visualizers.diagram_generator import DiagramGenerator
from src.reporters.report_generator import ReportGenerator


def analyze_codebase(codebase_path: str, language: str):
    print(f"Analyzing codebase: {codebase_path}")
    print(f"Language: {language}\n")
    
    print("Step 1: Parsing codebase...")
    parser = CodebaseParser(language=language)
    parsed_data = parser.parse_directory(codebase_path)
    print(f"  ✓ Parsed {parsed_data['total_files']} files\n")
    
    print("Step 2: Analyzing AST...")
    ast_analyzer = ASTAnalyzer()
    ast_results = ast_analyzer.analyze(parsed_data)
    print(f"  ✓ Found {ast_results['total_functions']} functions")
    print(f"  ✓ Found {ast_results['total_classes']} classes\n")
    
    print("Step 3: Analyzing dependencies...")
    dep_analyzer = DependencyAnalyzer()
    dependencies = dep_analyzer.analyze(parsed_data)
    print(f"  ✓ Analyzed dependencies")
    print(f"  ✓ Found {len(dependencies.get('circular_dependencies', []))} circular dependencies\n")
    
    print("Step 4: Running architecture analysis...")
    arch_agent = ArchitectureAgent()
    architecture = arch_agent.analyze(parsed_data, ast_results, dependencies)
    print(f"  ✓ Identified {len(architecture['components'])} components")
    print(f"  ✓ Detected {len(architecture['patterns'])} architectural patterns\n")
    
    print("Step 5: Running defect detection...")
    defect_agent = DefectDetectionAgent()
    defects = defect_agent.detect(parsed_data, ast_results, architecture)
    print(f"  ✓ Found {len(defects)} potential issues\n")
    
    print("Step 6: Generating visualizations...")
    visualizer = DiagramGenerator(output_dir='outputs')
    visualizer.generate_architecture_diagram(architecture)
    visualizer.generate_dependency_graph(dependencies)
    visualizer.generate_domain_model(architecture)
    print("  ✓ Generated diagrams\n")
    
    print("Step 7: Generating reports...")
    reporter = ReportGenerator(output_dir='outputs')
    report_path = reporter.generate_comprehensive_report(
        architecture=architecture,
        dependencies=dependencies,
        defects=defects,
        ast_results=ast_results
    )
    print(f"  ✓ Generated reports in outputs/\n")
    
    print("=" * 60)
    print("ANALYSIS COMPLETE")
    print("=" * 60)
    print(f"Total Files: {parsed_data['total_files']}")
    print(f"Total Lines: {ast_results['total_lines']}")
    print(f"Total Functions: {ast_results['total_functions']}")
    print(f"Total Classes: {ast_results['total_classes']}")
    print(f"Components: {len(architecture['components'])}")
    print(f"Defects Found: {len(defects)}")
    print(f"\nReports saved to: outputs/")
    print("=" * 60)


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python sample_analysis.py <codebase_path> <language>")
        print("Example: python sample_analysis.py /path/to/code cpp")
        sys.exit(1)
    
    codebase_path = sys.argv[1]
    language = sys.argv[2]
    
    if not os.path.exists(codebase_path):
        print(f"Error: Path does not exist: {codebase_path}")
        sys.exit(1)
    
    if language not in ['c', 'cpp', 'java']:
        print(f"Error: Unsupported language: {language}")
        print("Supported languages: c, cpp, java")
        sys.exit(1)
    
    analyze_codebase(codebase_path, language)
