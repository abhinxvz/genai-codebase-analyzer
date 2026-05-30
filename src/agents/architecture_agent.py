"""
AI agent for architecture understanding and system design extraction.
Uses LLM to analyze code structure and derive architectural patterns.
"""

from typing import Dict, List, Any
import os

from ..utils.logger import setup_logger
from ..utils.llm_client import LLMClient

logger = setup_logger(__name__)


class ArchitectureAgent:
    """AI agent that understands and extracts system architecture."""
    
    def __init__(self):
        self.llm_client = LLMClient()
        
    def analyze(self, parsed_data: Dict[str, Any], 
                ast_results: Dict[str, Any],
                dependencies: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze codebase architecture using AI.
        
        Args:
            parsed_data: Parsed codebase data
            ast_results: AST analysis results
            dependencies: Dependency analysis results
            
        Returns:
            Architecture analysis results
        """
        logger.info("Starting architecture analysis with AI agent...")
        
        # Prepare context for LLM
        context = self._prepare_context(parsed_data, ast_results, dependencies)
        
        # Identify architectural patterns
        patterns = self._identify_patterns(context)
        
        # Extract components and layers
        components = self._extract_components(context, dependencies)
        
        # Identify domain model
        domain_model = self._extract_domain_model(context, ast_results)
        
        # Generate architecture summary
        summary = self._generate_summary(patterns, components, domain_model)
        
        results = {
            'patterns': patterns,
            'components': components,
            'domain_model': domain_model,
            'layers': self._identify_layers(components),
            'summary': summary,
            'recommendations': self._generate_recommendations(patterns, components)
        }
        
        logger.info(f"Architecture analysis complete: {len(components)} components identified")
        
        return results
    
    def _prepare_context(self, parsed_data: Dict[str, Any],
                        ast_results: Dict[str, Any],
                        dependencies: Dict[str, Any]) -> str:
        """Prepare context summary for LLM."""
        context = f"""
Codebase Analysis Context:
- Language: {parsed_data['language']}
- Total Files: {parsed_data['total_files']}
- Total Lines: {ast_results['total_lines']}
- Total Functions: {ast_results['total_functions']}
- Total Classes: {ast_results['total_classes']}

File Structure:
"""
        # Add file listing
        for file_data in parsed_data['files'][:20]:  # Limit to first 20 files
            context += f"- {file_data['name']}: {len(file_data['functions'])} functions, {len(file_data['classes'])} classes\n"
        
        # Add dependency information
        context += f"\nDependency Metrics:\n"
        context += f"- Circular Dependencies: {len(dependencies.get('circular_dependencies', []))}\n"
        context += f"- Average Instability: {dependencies.get('coupling_metrics', {}).get('average_instability', 0):.2f}\n"
        
        return context
    
    def _identify_patterns(self, context: str) -> List[Dict[str, Any]]:
        """Identify architectural patterns using LLM."""
        prompt = f"""
Analyze the following codebase and identify architectural patterns:

{context}

Identify common architectural patterns such as:
- Layered Architecture
- MVC (Model-View-Controller)
- Microservices
- Client-Server
- Event-Driven
- Repository Pattern
- Factory Pattern
- Singleton Pattern

Return a list of identified patterns with confidence scores.
"""
        
        try:
            response = self.llm_client.generate(prompt, max_tokens=1000)
            patterns = self._parse_patterns_response(response)
            return patterns
        except Exception as e:
            logger.error(f"Error identifying patterns: {e}")
            return self._fallback_pattern_detection(context)
    
    def _extract_components(self, context: str, dependencies: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract system components."""
        components = []
        
        # Group files by directory to identify components
        module_deps = dependencies.get('module_dependencies', {})
        
        for module_path in module_deps.keys():
            component_name = os.path.basename(module_path) or 'root'
            components.append({
                'name': component_name,
                'path': module_path,
                'type': self._infer_component_type(component_name),
                'dependencies': module_deps.get(module_path, [])
            })
        
        return components
    
    def _extract_domain_model(self, context: str, ast_results: Dict[str, Any]) -> Dict[str, Any]:
        """Extract domain model entities and relationships."""
        classes = ast_results.get('symbol_table', {}).get('classes', {})
        
        entities = []
        for class_name, class_info in classes.items():
            entities.append({
                'name': class_name,
                'type': 'entity',
                'file': class_info['file'],
                'relationships': []
            })
        
        return {
            'entities': entities,
            'relationships': self._infer_relationships(entities)
        }
    
    def _identify_layers(self, components: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Identify architectural layers."""
        layers = []
        
        layer_keywords = {
            'presentation': ['ui', 'view', 'controller', 'web', 'api', 'rest'],
            'business': ['service', 'business', 'logic', 'domain', 'core'],
            'data': ['data', 'repository', 'dao', 'database', 'persistence', 'model'],
            'infrastructure': ['util', 'helper', 'common', 'config', 'infrastructure']
        }
        
        for component in components:
            name_lower = component['name'].lower()
            
            for layer_name, keywords in layer_keywords.items():
                if any(keyword in name_lower for keyword in keywords):
                    layers.append({
                        'layer': layer_name,
                        'component': component['name']
                    })
                    break
        
        return layers
    
    def _generate_summary(self, patterns: List[Dict[str, Any]],
                         components: List[Dict[str, Any]],
                         domain_model: Dict[str, Any]) -> str:
        """Generate architecture summary."""
        summary = f"System Architecture Summary:\n\n"
        summary += f"Identified {len(components)} components and {len(domain_model['entities'])} domain entities.\n\n"
        
        if patterns:
            summary += "Architectural Patterns:\n"
            for pattern in patterns[:3]:
                summary += f"- {pattern['name']}: {pattern.get('description', 'N/A')}\n"
        
        return summary
    
    def _generate_recommendations(self, patterns: List[Dict[str, Any]],
                                 components: List[Dict[str, Any]]) -> List[str]:
        """Generate architectural recommendations."""
        recommendations = []
        
        if len(components) > 50:
            recommendations.append("Consider modularizing the system - high number of components detected")
        
        if not patterns:
            recommendations.append("No clear architectural patterns detected - consider refactoring for better structure")
        
        recommendations.append("Implement dependency injection for better testability")
        recommendations.append("Consider adding API documentation for public interfaces")
        
        return recommendations
    
    def _parse_patterns_response(self, response: str) -> List[Dict[str, Any]]:
        """Parse LLM response for patterns."""
        # Simplified parsing - in production, use structured output
        patterns = []
        common_patterns = ['Layered', 'MVC', 'Repository', 'Factory', 'Singleton']
        
        for pattern in common_patterns:
            if pattern.lower() in response.lower():
                patterns.append({
                    'name': pattern,
                    'confidence': 0.7,
                    'description': f'{pattern} pattern detected in codebase'
                })
        
        return patterns
    
    def _fallback_pattern_detection(self, context: str) -> List[Dict[str, Any]]:
        """Fallback pattern detection without LLM."""
        patterns = []
        
        if 'controller' in context.lower() and 'model' in context.lower():
            patterns.append({
                'name': 'MVC',
                'confidence': 0.6,
                'description': 'MVC pattern detected based on naming conventions'
            })
        
        return patterns
    
    def _infer_component_type(self, name: str) -> str:
        """Infer component type from name."""
        name_lower = name.lower()
        
        if any(k in name_lower for k in ['controller', 'api', 'rest']):
            return 'api'
        elif any(k in name_lower for k in ['service', 'business']):
            return 'service'
        elif any(k in name_lower for k in ['data', 'repository', 'dao']):
            return 'data'
        elif any(k in name_lower for k in ['model', 'entity']):
            return 'model'
        else:
            return 'module'
    
    def _infer_relationships(self, entities: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Infer relationships between entities."""
        relationships = []
        
        # Simple heuristic: entities in same file might be related
        file_groups = {}
        for entity in entities:
            file_path = entity['file']
            if file_path not in file_groups:
                file_groups[file_path] = []
            file_groups[file_path].append(entity['name'])
        
        for entities_in_file in file_groups.values():
            if len(entities_in_file) > 1:
                for i in range(len(entities_in_file) - 1):
                    relationships.append({
                        'from': entities_in_file[i],
                        'to': entities_in_file[i + 1],
                        'type': 'association'
                    })
        
        return relationships
