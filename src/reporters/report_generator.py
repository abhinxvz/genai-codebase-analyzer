"""
Report generation module for creating structured analysis reports.
"""

import os
import json
from typing import Dict, Any, List
from datetime import datetime

from ..utils.logger import setup_logger

logger = setup_logger(__name__)


class ReportGenerator:
    """Generate comprehensive analysis reports in various formats."""
    
    def __init__(self, output_dir: str = 'outputs'):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
    def generate_comprehensive_report(self, architecture: Dict[str, Any],
                                     dependencies: Dict[str, Any],
                                     defects: List[Dict[str, Any]],
                                     ast_results: Dict[str, Any]):
        """Generate comprehensive analysis report."""
        logger.info("Generating comprehensive report...")
        
        report = {
            'metadata': {
                'generated_at': datetime.now().isoformat(),
                'analyzer_version': '1.0.0'
            },
            'summary': self._create_summary(architecture, dependencies, defects, ast_results),
            'architecture': architecture,
            'dependencies': dependencies,
            'defects': defects,
            'metrics': ast_results
        }
        
        # Save JSON report
        json_path = os.path.join(self.output_dir, 'analysis_report.json')
        with open(json_path, 'w') as f:
            json.dump(report, f, indent=2)
        
        # Generate HTML report
        html_path = self._generate_html_report(report)
        
        # Generate Markdown report
        md_path = self._generate_markdown_report(report)
        
        logger.info(f"Reports generated: {json_path}, {html_path}, {md_path}")
        
        return json_path
    
    def generate_defect_report(self, defects: List[Dict[str, Any]], 
                              format: str = 'json') -> str:
        """Generate defect-specific report."""
        logger.info(f"Generating defect report in {format} format...")
        
        if format == 'json':
            return self._generate_json_defect_report(defects)
        elif format == 'html':
            return self._generate_html_defect_report(defects)
        elif format == 'markdown':
            return self._generate_markdown_defect_report(defects)
        else:
            raise ValueError(f"Unsupported format: {format}")
    
    def _create_summary(self, architecture: Dict[str, Any],
                       dependencies: Dict[str, Any],
                       defects: List[Dict[str, Any]],
                       ast_results: Dict[str, Any]) -> Dict[str, Any]:
        """Create executive summary."""
        defect_counts = {}
        for defect in defects:
            severity = defect['severity']
            defect_counts[severity] = defect_counts.get(severity, 0) + 1
        
        return {
            'total_files': ast_results.get('total_files', 0),
            'total_lines': ast_results.get('total_lines', 0),
            'total_functions': ast_results.get('total_functions', 0),
            'total_classes': ast_results.get('total_classes', 0),
            'total_components': len(architecture.get('components', [])),
            'total_defects': len(defects),
            'defects_by_severity': defect_counts,
            'circular_dependencies': len(dependencies.get('circular_dependencies', [])),
            'average_complexity': ast_results.get('complexity_metrics', {}).get('average_complexity', 0)
        }
    
    def _generate_json_defect_report(self, defects: List[Dict[str, Any]]) -> str:
        """Generate JSON defect report."""
        report_path = os.path.join(self.output_dir, 'defects.json')
        
        report = {
            'generated_at': datetime.now().isoformat(),
            'total_defects': len(defects),
            'defects': defects
        }
        
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=2)
        
        return report_path
    
    def _generate_html_defect_report(self, defects: List[Dict[str, Any]]) -> str:
        """Generate HTML defect report."""
        report_path = os.path.join(self.output_dir, 'defects.html')
        
        html = self._create_html_template()
        html += "<h1>Defect Analysis Report</h1>\n"
        html += f"<p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>\n"
        html += f"<p>Total Defects: {len(defects)}</p>\n"
        
        # Group by severity
        severity_groups = {}
        for defect in defects:
            severity = defect['severity']
            if severity not in severity_groups:
                severity_groups[severity] = []
            severity_groups[severity].append(defect)
        
        for severity in ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW', 'INFO']:
            if severity in severity_groups:
                html += f"<h2>{severity} ({len(severity_groups[severity])})</h2>\n"
                html += "<table>\n"
                html += "<tr><th>Type</th><th>File</th><th>Description</th><th>Recommendation</th></tr>\n"
                
                for defect in severity_groups[severity]:
                    html += "<tr>\n"
                    html += f"<td>{defect['type']}</td>\n"
                    html += f"<td>{defect.get('file', defect.get('component', 'N/A'))}</td>\n"
                    html += f"<td>{defect['description']}</td>\n"
                    html += f"<td>{defect['recommendation']}</td>\n"
                    html += "</tr>\n"
                
                html += "</table>\n"
        
        html += "</body></html>"
        
        with open(report_path, 'w') as f:
            f.write(html)
        
        return report_path
    
    def _generate_markdown_defect_report(self, defects: List[Dict[str, Any]]) -> str:
        """Generate Markdown defect report."""
        report_path = os.path.join(self.output_dir, 'defects.md')
        
        md = "# Defect Analysis Report\n\n"
        md += f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        md += f"**Total Defects:** {len(defects)}\n\n"
        
        # Group by severity
        severity_groups = {}
        for defect in defects:
            severity = defect['severity']
            if severity not in severity_groups:
                severity_groups[severity] = []
            severity_groups[severity].append(defect)
        
        for severity in ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW', 'INFO']:
            if severity in severity_groups:
                md += f"## {severity} ({len(severity_groups[severity])})\n\n"
                
                for i, defect in enumerate(severity_groups[severity], 1):
                    md += f"### {i}. {defect['type']}\n\n"
                    md += f"- **File:** {defect.get('file', defect.get('component', 'N/A'))}\n"
                    if 'line' in defect:
                        md += f"- **Line:** {defect['line']}\n"
                    md += f"- **Description:** {defect['description']}\n"
                    md += f"- **Recommendation:** {defect['recommendation']}\n"
                    md += f"- **Category:** {defect.get('category', 'general')}\n\n"
        
        with open(report_path, 'w') as f:
            f.write(md)
        
        return report_path
    
    def _generate_html_report(self, report: Dict[str, Any]) -> str:
        """Generate comprehensive HTML report."""
        report_path = os.path.join(self.output_dir, 'analysis_report.html')
        
        html = self._create_html_template()
        html += "<h1>Codebase Analysis Report</h1>\n"
        
        # Summary section
        summary = report['summary']
        html += "<h2>Executive Summary</h2>\n"
        html += "<table>\n"
        html += f"<tr><td>Total Files</td><td>{summary['total_files']}</td></tr>\n"
        html += f"<tr><td>Total Lines</td><td>{summary['total_lines']}</td></tr>\n"
        html += f"<tr><td>Total Functions</td><td>{summary['total_functions']}</td></tr>\n"
        html += f"<tr><td>Total Classes</td><td>{summary['total_classes']}</td></tr>\n"
        html += f"<tr><td>Total Components</td><td>{summary['total_components']}</td></tr>\n"
        html += f"<tr><td>Total Defects</td><td>{summary['total_defects']}</td></tr>\n"
        html += "</table>\n"
        
        # Architecture section
        html += "<h2>Architecture</h2>\n"
        html += f"<p>{report['architecture'].get('summary', 'No summary available')}</p>\n"
        
        html += "</body></html>"
        
        with open(report_path, 'w') as f:
            f.write(html)
        
        return report_path
    
    def _generate_markdown_report(self, report: Dict[str, Any]) -> str:
        """Generate comprehensive Markdown report."""
        report_path = os.path.join(self.output_dir, 'analysis_report.md')
        
        md = "# Codebase Analysis Report\n\n"
        md += f"**Generated:** {report['metadata']['generated_at']}\n\n"
        
        # Summary
        summary = report['summary']
        md += "## Executive Summary\n\n"
        md += f"- **Total Files:** {summary['total_files']}\n"
        md += f"- **Total Lines:** {summary['total_lines']}\n"
        md += f"- **Total Functions:** {summary['total_functions']}\n"
        md += f"- **Total Classes:** {summary['total_classes']}\n"
        md += f"- **Total Components:** {summary['total_components']}\n"
        md += f"- **Total Defects:** {summary['total_defects']}\n\n"
        
        # Architecture
        md += "## Architecture\n\n"
        md += f"{report['architecture'].get('summary', 'No summary available')}\n\n"
        
        # Recommendations
        recommendations = report['architecture'].get('recommendations', [])
        if recommendations:
            md += "## Recommendations\n\n"
            for rec in recommendations:
                md += f"- {rec}\n"
        
        with open(report_path, 'w') as f:
            f.write(md)
        
        return report_path
    
    def _create_html_template(self) -> str:
        """Create HTML template with styling."""
        return """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Codebase Analysis Report</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        h1 { color: #333; }
        h2 { color: #666; margin-top: 30px; }
        table { border-collapse: collapse; width: 100%; margin: 20px 0; }
        th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
        th { background-color: #4CAF50; color: white; }
        tr:nth-child(even) { background-color: #f2f2f2; }
    </style>
</head>
<body>
"""
