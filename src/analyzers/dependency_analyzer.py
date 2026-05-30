"""
Dependency analysis module for extracting module and component relationships.
"""

from typing import Dict, List, Any, Set
from collections import defaultdict
import os

from ..utils.logger import setup_logger

logger = setup_logger(__name__)


class DependencyAnalyzer:
    """Analyze dependencies between modules and components."""
    
    def __init__(self):
        self.dependency_graph = defaultdict(set)
        
    def analyze(self, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze dependencies in the codebase.
        
        Args:
            parsed_data: Output from CodebaseParser
            
        Returns:
            Dictionary containing dependency information
        """
        logger.info("Starting dependency analysis...")
        
        files = parsed_data['files']
        language = parsed_data['language']
        
        # Build file-to-file dependencies
        file_dependencies = self._build_file_dependencies(files, language)
        
        # Build module dependencies
        module_dependencies = self._build_module_dependencies(files, file_dependencies)
        
        # Detect circular dependencies
        circular_deps = self._detect_circular_dependencies(file_dependencies)
        
        # Calculate coupling metrics
        coupling_metrics = self._calculate_coupling_metrics(file_dependencies)
        
        results = {
            'file_dependencies': file_dependencies,
            'module_dependencies': module_dependencies,
            'circular_dependencies': circular_deps,
            'coupling_metrics': coupling_metrics,
            'dependency_graph': self._create_graph_data(file_dependencies)
        }
        
        logger.info(f"Dependency analysis complete: {len(file_dependencies)} files analyzed, "
                   f"{len(circular_deps)} circular dependencies found")
        
        return results
    
    def _build_file_dependencies(self, files: List[Dict[str, Any]], language: str) -> Dict[str, Set[str]]:
        """Build file-to-file dependency graph."""
        dependencies = defaultdict(set)
        
        # Create mapping of file names to paths
        file_map = {os.path.basename(f['path']): f['path'] for f in files}
        
        for file_data in files:
            file_path = file_data['path']
            
            if language in ['c', 'cpp']:
                # Analyze #include statements
                for include in file_data.get('includes', []):
                    # Extract included file name
                    if '"' in include:
                        included_file = include.split('"')[1]
                    elif '<' in include:
                        included_file = include.split('<')[1].split('>')[0]
                    else:
                        continue
                    
                    # Find matching file in codebase
                    included_basename = os.path.basename(included_file)
                    if included_basename in file_map:
                        dependencies[file_path].add(file_map[included_basename])
            
            elif language == 'java':
                # Analyze import statements
                for import_stmt in file_data.get('imports', []):
                    # Extract class name from import
                    if 'import ' in import_stmt:
                        imported = import_stmt.replace('import ', '').replace(';', '').strip()
                        class_name = imported.split('.')[-1]
                        
                        # Find file containing this class
                        for other_file in files:
                            for cls in other_file.get('classes', []):
                                if cls['name'] == class_name:
                                    dependencies[file_path].add(other_file['path'])
        
        return {k: list(v) for k, v in dependencies.items()}
    
    def _build_module_dependencies(self, files: List[Dict[str, Any]], 
                                   file_dependencies: Dict[str, List[str]]) -> Dict[str, Set[str]]:
        """Build module-level dependencies."""
        module_deps = defaultdict(set)
        
        # Group files by directory (module)
        file_to_module = {}
        for file_data in files:
            path = file_data['path']
            module = os.path.dirname(path)
            file_to_module[path] = module
        
        # Aggregate file dependencies to module level
        for file_path, deps in file_dependencies.items():
            source_module = file_to_module.get(file_path)
            if not source_module:
                continue
            
            for dep_file in deps:
                target_module = file_to_module.get(dep_file)
                if target_module and target_module != source_module:
                    module_deps[source_module].add(target_module)
        
        return {k: list(v) for k, v in module_deps.items()}
    
    def _detect_circular_dependencies(self, dependencies: Dict[str, List[str]]) -> List[List[str]]:
        """Detect circular dependencies using DFS."""
        circular = []
        visited = set()
        rec_stack = set()
        
        def dfs(node: str, path: List[str]):
            visited.add(node)
            rec_stack.add(node)
            path.append(node)
            
            for neighbor in dependencies.get(node, []):
                if neighbor not in visited:
                    dfs(neighbor, path.copy())
                elif neighbor in rec_stack:
                    # Found a cycle
                    cycle_start = path.index(neighbor)
                    cycle = path[cycle_start:] + [neighbor]
                    if cycle not in circular:
                        circular.append(cycle)
            
            rec_stack.remove(node)
        
        for node in dependencies.keys():
            if node not in visited:
                dfs(node, [])
        
        return circular
    
    def _calculate_coupling_metrics(self, dependencies: Dict[str, List[str]]) -> Dict[str, Any]:
        """Calculate coupling metrics."""
        if not dependencies:
            return {}
        
        # Afferent coupling (Ca): number of files that depend on this file
        afferent = defaultdict(int)
        for deps in dependencies.values():
            for dep in deps:
                afferent[dep] += 1
        
        # Efferent coupling (Ce): number of files this file depends on
        efferent = {file: len(deps) for file, deps in dependencies.items()}
        
        # Instability (I = Ce / (Ce + Ca))
        instability = {}
        all_files = set(dependencies.keys()) | set(afferent.keys())
        
        for file in all_files:
            ce = efferent.get(file, 0)
            ca = afferent.get(file, 0)
            total = ce + ca
            instability[file] = ce / total if total > 0 else 0
        
        return {
            'afferent_coupling': dict(afferent),
            'efferent_coupling': efferent,
            'instability': instability,
            'average_instability': sum(instability.values()) / len(instability) if instability else 0,
            'highly_coupled_files': [
                file for file, ce in efferent.items() if ce > 10
            ]
        }
    
    def _create_graph_data(self, dependencies: Dict[str, List[str]]) -> Dict[str, Any]:
        """Create graph data structure for visualization."""
        nodes = set()
        edges = []
        
        for source, targets in dependencies.items():
            nodes.add(source)
            for target in targets:
                nodes.add(target)
                edges.append({'source': source, 'target': target})
        
        return {
            'nodes': [{'id': node, 'label': os.path.basename(node)} for node in nodes],
            'edges': edges
        }
