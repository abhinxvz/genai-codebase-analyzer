"""
AI agent for defect detection and anti-pattern identification.
Simulates execution paths to identify potential issues.
"""

from typing import Dict, List, Any
import re

from ..utils.logger import setup_logger
from ..utils.llm_client import LLMClient

logger = setup_logger(__name__)


class DefectDetectionAgent:
    """AI agent that detects defects, anti-patterns, and code smells."""
    
    SEVERITY_LEVELS = ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW', 'INFO']
    
    def __init__(self):
        self.llm_client = LLMClient()
        self.defects = []
        
    def detect(self, parsed_data: Dict[str, Any],
               ast_results: Dict[str, Any],
               architecture: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Detect defects and anti-patterns in codebase.
        
        Args:
            parsed_data: Parsed codebase data
            ast_results: AST analysis results
            architecture: Architecture analysis results
            
        Returns:
            List of detected defects
        """
        logger.info("Starting defect detection with AI agent...")
        
        self.defects = []
        
        # Run various detection strategies
        self._detect_complexity_issues(ast_results)
        self._detect_dependency_issues(architecture)
        self._detect_code_smells(parsed_data)
        self._detect_security_issues(parsed_data)
        self._detect_anti_patterns(parsed_data, architecture)
        self._simulate_execution_paths(parsed_data, ast_results)
        
        # Sort by severity
        self.defects.sort(key=lambda x: self.SEVERITY_LEVELS.index(x['severity']))
        
        logger.info(f"Defect detection complete: {len(self.defects)} issues found")
        
        return self.defects
    
    def _detect_complexity_issues(self, ast_results: Dict[str, Any]):
        """Detect high complexity issues."""
        complexity_metrics = ast_results.get('complexity_metrics', {})
        
        high_complexity_files = complexity_metrics.get('high_complexity_files', [])
        for file_path in high_complexity_files:
            self.defects.append({
                'type': 'HIGH_COMPLEXITY',
                'severity': 'MEDIUM',
                'file': file_path,
                'description': 'File has high cyclomatic complexity',
                'recommendation': 'Consider refactoring into smaller functions',
                'category': 'maintainability'
            })
        
        # Check maintainability
        for file_metric in ast_results.get('file_metrics', []):
            if file_metric['maintainability_index'] < 20:
                self.defects.append({
                    'type': 'LOW_MAINTAINABILITY',
                    'severity': 'HIGH',
                    'file': file_metric['path'],
                    'description': f"Low maintainability index: {file_metric['maintainability_index']:.2f}",
                    'recommendation': 'Refactor to improve code maintainability',
                    'category': 'maintainability'
                })
    
    def _detect_dependency_issues(self, architecture: Dict[str, Any]):
        """Detect dependency-related issues."""
        # Check for circular dependencies
        components = architecture.get('components', [])
        
        for component in components:
            deps = component.get('dependencies', [])
            if len(deps) > 10:
                self.defects.append({
                    'type': 'HIGH_COUPLING',
                    'severity': 'MEDIUM',
                    'component': component['name'],
                    'description': f"Component has {len(deps)} dependencies",
                    'recommendation': 'Reduce coupling by applying dependency inversion',
                    'category': 'architecture'
                })
    
    def _detect_code_smells(self, parsed_data: Dict[str, Any]):
        """Detect common code smells."""
        for file_data in parsed_data['files']:
            source = file_data['source']
            file_path = file_data['path']
            
            # Long method detection
            for func in file_data['functions']:
                if 'line' in func:
                    # Estimate function length (simplified)
                    if source.count('\n') > 100:
                        self.defects.append({
                            'type': 'LONG_METHOD',
                            'severity': 'LOW',
                            'file': file_path,
                            'function': func['name'],
                            'line': func['line'],
                            'description': 'Function appears to be very long',
                            'recommendation': 'Break down into smaller, focused functions',
                            'category': 'code_smell'
                        })
            
            # Duplicate code detection (simplified)
            lines = source.split('\n')
            if len(lines) != len(set(lines)):
                self.defects.append({
                    'type': 'DUPLICATE_CODE',
                    'severity': 'LOW',
                    'file': file_path,
                    'description': 'Potential duplicate code detected',
                    'recommendation': 'Extract common code into reusable functions',
                    'category': 'code_smell'
                })
            
            # Magic numbers
            magic_numbers = re.findall(r'\b\d{3,}\b', source)
            if len(magic_numbers) > 5:
                self.defects.append({
                    'type': 'MAGIC_NUMBERS',
                    'severity': 'LOW',
                    'file': file_path,
                    'description': 'Multiple magic numbers found',
                    'recommendation': 'Replace magic numbers with named constants',
                    'category': 'code_smell'
                })
    
    def _detect_security_issues(self, parsed_data: Dict[str, Any]):
        """Detect potential security vulnerabilities."""
        security_patterns = {
            'SQL_INJECTION': [r'execute\s*\(.*\+.*\)', r'query\s*\(.*\+.*\)'],
            'BUFFER_OVERFLOW': [r'strcpy\s*\(', r'gets\s*\(', r'sprintf\s*\('],
            'HARDCODED_CREDENTIALS': [r'password\s*=\s*["\']', r'api_key\s*=\s*["\']'],
            'UNSAFE_DESERIALIZATION': [r'pickle\.loads', r'eval\s*\(', r'exec\s*\(']
        }
        
        for file_data in parsed_data['files']:
            source = file_data['source']
            file_path = file_data['path']
            
            for vuln_type, patterns in security_patterns.items():
                for pattern in patterns:
                    matches = re.finditer(pattern, source, re.IGNORECASE)
                    for match in matches:
                        line_num = source[:match.start()].count('\n') + 1
                        self.defects.append({
                            'type': vuln_type,
                            'severity': 'CRITICAL' if 'INJECTION' in vuln_type or 'OVERFLOW' in vuln_type else 'HIGH',
                            'file': file_path,
                            'line': line_num,
                            'description': f'Potential {vuln_type.replace("_", " ").lower()} vulnerability',
                            'recommendation': self._get_security_recommendation(vuln_type),
                            'category': 'security'
                        })
    
    def _detect_anti_patterns(self, parsed_data: Dict[str, Any], architecture: Dict[str, Any]):
        """Detect architectural anti-patterns."""
        # God Object detection
        for file_data in parsed_data['files']:
            if len(file_data['functions']) > 30 or len(file_data['classes']) > 10:
                self.defects.append({
                    'type': 'GOD_OBJECT',
                    'severity': 'HIGH',
                    'file': file_data['path'],
                    'description': 'File contains too many responsibilities (God Object)',
                    'recommendation': 'Split into multiple focused classes/modules',
                    'category': 'anti_pattern'
                })
        
        # Circular dependencies
        components = architecture.get('components', [])
        visited = set()
        
        for component in components:
            if self._has_circular_dependency(component, components, visited):
                self.defects.append({
                    'type': 'CIRCULAR_DEPENDENCY',
                    'severity': 'HIGH',
                    'component': component['name'],
                    'description': 'Circular dependency detected',
                    'recommendation': 'Refactor to remove circular dependencies',
                    'category': 'anti_pattern'
                })
    
    def _simulate_execution_paths(self, parsed_data: Dict[str, Any], ast_results: Dict[str, Any]):
        """Simulate execution paths to find potential runtime issues."""
        call_graph = ast_results.get('call_graph', {})
        
        # Detect potential null pointer dereferences
        for file_data in parsed_data['files']:
            source = file_data['source']
            file_path = file_data['path']
            
            # Look for pointer operations without null checks
            if parsed_data['language'] in ['c', 'cpp']:
                pointer_ops = re.finditer(r'(\w+)\s*->', source)
                for match in pointer_ops:
                    var_name = match.group(1)
                    # Check if there's a null check nearby (simplified)
                    context_start = max(0, match.start() - 200)
                    context = source[context_start:match.start()]
                    
                    if f'if ({var_name}' not in context and f'if(!{var_name}' not in context:
                        line_num = source[:match.start()].count('\n') + 1
                        self.defects.append({
                            'type': 'NULL_POINTER_RISK',
                            'severity': 'HIGH',
                            'file': file_path,
                            'line': line_num,
                            'description': f'Potential null pointer dereference: {var_name}',
                            'recommendation': 'Add null check before dereferencing pointer',
                            'category': 'runtime_error'
                        })
        
        # Detect unreachable code
        for func_name, called_funcs in call_graph.items():
            if not called_funcs and func_name not in ['main', 'Main']:
                self.defects.append({
                    'type': 'DEAD_CODE',
                    'severity': 'LOW',
                    'function': func_name,
                    'description': f'Function {func_name} appears to be unused',
                    'recommendation': 'Remove unused code or add proper integration',
                    'category': 'maintainability'
                })
    
    def _get_security_recommendation(self, vuln_type: str) -> str:
        """Get security recommendation for vulnerability type."""
        recommendations = {
            'SQL_INJECTION': 'Use parameterized queries or prepared statements',
            'BUFFER_OVERFLOW': 'Use safe string functions (strncpy, fgets, snprintf)',
            'HARDCODED_CREDENTIALS': 'Store credentials in environment variables or secure vaults',
            'UNSAFE_DESERIALIZATION': 'Avoid eval/exec, use safe deserialization methods'
        }
        return recommendations.get(vuln_type, 'Review and fix security issue')
    
    def _has_circular_dependency(self, component: Dict[str, Any],
                                 all_components: List[Dict[str, Any]],
                                 visited: set) -> bool:
        """Check if component has circular dependency."""
        # Simplified circular dependency check
        component_name = component['name']
        
        if component_name in visited:
            return True
        
        visited.add(component_name)
        
        for dep_path in component.get('dependencies', []):
            dep_name = dep_path.split('/')[-1]
            for other_comp in all_components:
                if other_comp['name'] == dep_name:
                    if self._has_circular_dependency(other_comp, all_components, visited.copy()):
                        return True
        
        return False
