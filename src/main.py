#!/usr/bin/env python3

import click
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

from parsers.code_parser import CodebaseParser
from analyzers.ast_analyzer import ASTAnalyzer
from analyzers.dependency_analyzer import DependencyAnalyzer
from agents.architecture_agent import ArchitectureAgent
from agents.defect_detection_agent import DefectDetectionAgent
from visualizers.diagram_generator import DiagramGenerator
from reporters.report_generator import ReportGenerator
from utils.logger import setup_logger

load_dotenv()
logger = setup_logger(__name__)


@click.group()
@click.version_option(version='1.0.0')
def cli():
    pass


@cli.command()
@click.option('--path', required=True, type=click.Path(exists=True))
@click.option('--language', required=True, type=click.Choice(['c', 'cpp', 'java']))
@click.option('--output-dir', default='outputs')
@click.option('--config', default='config/analyzer_config.yaml')
def analyze(path, language, output_dir, config):
    logger.info(f"Starting analysis of {path} ({language})")
    
    try:
        logger.info("Parsing codebase...")
        parser = CodebaseParser(language=language)
        parsed_data = parser.parse_directory(path)
        
        logger.info("Analyzing AST...")
        ast_analyzer = ASTAnalyzer()
        ast_results = ast_analyzer.analyze(parsed_data)
        
        logger.info("Analyzing dependencies...")
        dep_analyzer = DependencyAnalyzer()
        dependencies = dep_analyzer.analyze(parsed_data)
        
        logger.info("Running architecture analysis agent...")
        arch_agent = ArchitectureAgent()
        architecture = arch_agent.analyze(parsed_data, ast_results, dependencies)
        
        logger.info("Running defect detection agent...")
        defect_agent = DefectDetectionAgent()
        defects = defect_agent.detect(parsed_data, ast_results, architecture)
        
        logger.info("Generating diagrams...")
        visualizer = DiagramGenerator(output_dir=output_dir)
        visualizer.generate_architecture_diagram(architecture)
        visualizer.generate_dependency_graph(dependencies)
        visualizer.generate_domain_model(architecture)
        
        logger.info("Generating reports...")
        reporter = ReportGenerator(output_dir=output_dir)
        reporter.generate_comprehensive_report(
            architecture=architecture,
            dependencies=dependencies,
            defects=defects,
            ast_results=ast_results
        )
        
        logger.info(f"Analysis complete! Results saved to {output_dir}")
        click.echo(f"✓ Analysis complete! Check {output_dir} for results.")
        
    except Exception as e:
        logger.error(f"Analysis failed: {str(e)}", exc_info=True)
        click.echo(f"✗ Analysis failed: {str(e)}", err=True)
        sys.exit(1)


@cli.command()
@click.option('--path', required=True, type=click.Path(exists=True))
@click.option('--language', required=True, type=click.Choice(['c', 'cpp', 'java']))
@click.option('--output', default='outputs/architecture.png')
def visualize(path, language, output):
    logger.info(f"Generating architecture diagram for {path}")
    
    try:
        parser = CodebaseParser(language=language)
        parsed_data = parser.parse_directory(path)
        
        ast_analyzer = ASTAnalyzer()
        ast_results = ast_analyzer.analyze(parsed_data)
        
        dep_analyzer = DependencyAnalyzer()
        dependencies = dep_analyzer.analyze(parsed_data)
        
        arch_agent = ArchitectureAgent()
        architecture = arch_agent.analyze(parsed_data, ast_results, dependencies)
        
        visualizer = DiagramGenerator(output_dir=os.path.dirname(output))
        visualizer.generate_architecture_diagram(architecture, filename=os.path.basename(output))
        
        logger.info(f"Diagram saved to {output}")
        click.echo(f"✓ Diagram saved to {output}")
        
    except Exception as e:
        logger.error(f"Visualization failed: {str(e)}", exc_info=True)
        click.echo(f"✗ Visualization failed: {str(e)}", err=True)
        sys.exit(1)


@cli.command()
@click.option('--path', required=True, type=click.Path(exists=True))
@click.option('--language', required=True, type=click.Choice(['c', 'cpp', 'java']))
@click.option('--report-format', default='json', type=click.Choice(['json', 'html', 'markdown']))
@click.option('--output-dir', default='outputs')
def detect_defects(path, language, report_format, output_dir):
    logger.info(f"Running defect detection on {path}")
    
    try:
        parser = CodebaseParser(language=language)
        parsed_data = parser.parse_directory(path)
        
        ast_analyzer = ASTAnalyzer()
        ast_results = ast_analyzer.analyze(parsed_data)
        
        dep_analyzer = DependencyAnalyzer()
        dependencies = dep_analyzer.analyze(parsed_data)
        
        arch_agent = ArchitectureAgent()
        architecture = arch_agent.analyze(parsed_data, ast_results, dependencies)
        
        defect_agent = DefectDetectionAgent()
        defects = defect_agent.detect(parsed_data, ast_results, architecture)
        
        reporter = ReportGenerator(output_dir=output_dir)
        report_path = reporter.generate_defect_report(defects, format=report_format)
        
        logger.info(f"Defect report saved to {report_path}")
        click.echo(f"✓ Defect report saved to {report_path}")
        click.echo(f"\nFound {len(defects)} potential issues:")
        for defect in defects[:5]:
            click.echo(f"  - {defect['severity']}: {defect['description']}")
        
    except Exception as e:
        logger.error(f"Defect detection failed: {str(e)}", exc_info=True)
        click.echo(f"✗ Defect detection failed: {str(e)}", err=True)
        sys.exit(1)


if __name__ == '__main__':
    cli()
