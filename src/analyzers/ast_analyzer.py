from typing import Dict, List, Any
from collections import defaultdict

from ..utils.logger import setup_logger

logger = setup_logger(__name__)


class ASTAnalyzer:
    
    def __init__(self):
        self.metrics = {}
        
    def analyze(self, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        logger.info("Starting AST analysis...")
        
        results = {
            'language': parsed_data['language'],
            'total_files': parsed_data['total_files'],
            'total_lines': 0,
            'total_functions': 0,
            'total_classes': 0,
            'complexity_metrics': {},
            'call_graph': {},
            'symbol_table': {},
            'file_metrics': []
        }
        
        for file_data in parsed_data['files']:
            file_metrics = self._analyze_file(file_data)
            results['file_metrics'].append(file_metrics)
            
            results['total_lines'] += file_data['lines']
            results['total_functions'] += len(file_data['functions'])
            results['total_classes'] += len(file_data['classes'])
        
        results['call_graph'] = self._build_call_graph(parsed_data['files'])
        results['symbol_table'] = self._build_symbol_table(parsed_data['files'])
        results['complexity_metrics'] = self._calculate_complexity_metrics(results)
        
        logger.info(f"AST analysis complete: {results['total_files']} files, "
                   f"{results['total_functions']} functions, {results['total_classes']} classes")
        
        return results
    
    def _analyze_file(self, file_data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'path': file_data['path'],
            'name': file_data['name'],
            'lines': file_data['lines'],
            'functions': len(file_data['functions']),
            'classes': len(file_data['classes']),
            'cyclomatic_complexity': self._estimate_complexity(file_data['source']),
            'maintainability_index': self._calculate_maintainability(file_data)
        }
    
    def _build_call_graph(self, files: List[Dict[str, Any]]) -> Dict[str, List[str]]:
        call_graph = defaultdict(list)
        
        all_functions = set()
        for file_data in files:
            for func in file_data['functions']:
                all_functions.add(func['name'])
        
        for file_data in files:
            source = file_data['source']
            for func in file_data['functions']:
                caller = func['name']
                for other_func in all_functions:
                    if other_func != caller and other_func in source:
                        call_graph[caller].append(other_func)
        
        return dict(call_graph)
    
    def _build_symbol_table(self, files: List[Dict[str, Any]]) -> Dict[str, Any]:
        symbol_table = {
            'functions': {},
            'classes': {},
            'variables': {}
        }
        
        for file_data in files:
            file_path = file_data['path']
            
            for func in file_data['functions']:
                symbol_table['functions'][func['name']] = {
                    'file': file_path,
                    'line': func['line'],
                    'signature': func.get('signature', '')
                }
            
            for cls in file_data['classes']:
                symbol_table['classes'][cls['name']] = {
                    'file': file_path,
                    'line': cls['line']
                }
        
        return symbol_table
    
    def _estimate_complexity(self, source_code: str) -> int:
        complexity = 1
        
        keywords = ['if', 'else', 'for', 'while', 'case', 'catch', '&&', '||']
        for keyword in keywords:
            complexity += source_code.count(keyword)
        
        return complexity
    
    def _calculate_maintainability(self, file_data: Dict[str, Any]) -> float:
        lines = file_data['lines']
        complexity = self._estimate_complexity(file_data['source'])
        
        if lines == 0:
            return 100.0
        
        mi = 171 - 5.2 * (complexity / lines * 100) - 0.23 * complexity - 16.2 * (lines / 1000)
        mi = max(0, min(100, mi))
        
        return round(mi, 2)
    
    def _calculate_complexity_metrics(self, results: Dict[str, Any]) -> Dict[str, Any]:
        if not results['file_metrics']:
            return {}
        
        complexities = [f['cyclomatic_complexity'] for f in results['file_metrics']]
        maintainabilities = [f['maintainability_index'] for f in results['file_metrics']]
        
        return {
            'average_complexity': sum(complexities) / len(complexities),
            'max_complexity': max(complexities),
            'average_maintainability': sum(maintainabilities) / len(maintainabilities),
            'min_maintainability': min(maintainabilities),
            'high_complexity_files': [
                f['path'] for f in results['file_metrics'] 
                if f['cyclomatic_complexity'] > 50
            ]
        }
