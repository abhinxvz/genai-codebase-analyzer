"""
Diagram and visualization generation module.
"""

import os
from typing import Dict, Any
import json

from ..utils.logger import setup_logger

logger = setup_logger(__name__)


class DiagramGenerator:
    """Generate architecture diagrams and dependency graphs."""
    
    def __init__(self, output_dir: str = 'outputs'):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
    def generate_architecture_diagram(self, architecture: Dict[str, Any], 
                                     filename: str = 'architecture.png'):
        """
        Generate system architecture diagram.
        
        Args:
            architecture: Architecture analysis results
            filename: Output filename
        """
        logger.info("Generating architecture diagram...")
        
        try:
            # Generate Mermaid diagram
            mermaid_code = self._create_architecture_mermaid(architecture)
            
            # Save Mermaid code
            mermaid_path = os.path.join(self.output_dir, 'architecture.mmd')
            with open(mermaid_path, 'w') as f:
                f.write(mermaid_code)
            
            logger.info(f"Architecture diagram saved to {mermaid_path}")
            
            # Try to generate PNG using graphviz if available
            self._try_generate_png(architecture, filename)
            
        except Exception as e:
            logger.error(f"Error generating architecture diagram: {e}")
    
    def generate_dependency_graph(self, dependencies: Dict[str, Any]):
        """Generate module dependency graph."""
        logger.info("Generating dependency graph...")
        
        try:
            mermaid_code = self._create_dependency_mermaid(dependencies)
            
            mermaid_path = os.path.join(self.output_dir, 'dependencies.mmd')
            with open(mermaid_path, 'w') as f:
                f.write(mermaid_code)
            
            # Also save as JSON for interactive visualization
            json_path = os.path.join(self.output_dir, 'dependencies.json')
            with open(json_path, 'w') as f:
                json.dump(dependencies.get('dependency_graph', {}), f, indent=2)
            
            logger.info(f"Dependency graph saved to {mermaid_path} and {json_path}")
            
        except Exception as e:
            logger.error(f"Error generating dependency graph: {e}")
    
    def generate_domain_model(self, architecture: Dict[str, Any]):
        """Generate domain model diagram."""
        logger.info("Generating domain model...")
        
        try:
            domain_model = architecture.get('domain_model', {})
            mermaid_code = self._create_domain_model_mermaid(domain_model)
            
            mermaid_path = os.path.join(self.output_dir, 'domain_model.mmd')
            with open(mermaid_path, 'w') as f:
                f.write(mermaid_code)
            
            logger.info(f"Domain model saved to {mermaid_path}")
            
        except Exception as e:
            logger.error(f"Error generating domain model: {e}")
    
    def _create_architecture_mermaid(self, architecture: Dict[str, Any]) -> str:
        """Create Mermaid diagram for architecture."""
        mermaid = "graph TB\n"
        mermaid += "    %% System Architecture Diagram\n\n"
        
        components = architecture.get('components', [])
        layers = architecture.get('layers', [])
        
        # Group components by layer
        layer_components = {}
        for layer_info in layers:
            layer = layer_info['layer']
            component = layer_info['component']
            if layer not in layer_components:
                layer_components[layer] = []
            layer_components[layer].append(component)
        
        # Add components
        for component in components:
            comp_id = component['name'].replace(' ', '_').replace('-', '_')
            comp_type = component.get('type', 'module')
            mermaid += f"    {comp_id}[{component['name']}]\n"
        
        # Add dependencies
        for component in components:
            comp_id = component['name'].replace(' ', '_').replace('-', '_')
            for dep in component.get('dependencies', []):
                dep_name = os.path.basename(dep)
                dep_id = dep_name.replace(' ', '_').replace('-', '_')
                mermaid += f"    {comp_id} --> {dep_id}\n"
        
        return mermaid
    
    def _create_dependency_mermaid(self, dependencies: Dict[str, Any]) -> str:
        """Create Mermaid diagram for dependencies."""
        mermaid = "graph LR\n"
        mermaid += "    %% Module Dependency Graph\n\n"
        
        graph_data = dependencies.get('dependency_graph', {})
        nodes = graph_data.get('nodes', [])
        edges = graph_data.get('edges', [])
        
        # Add nodes
        node_ids = {}
        for i, node in enumerate(nodes):
            node_id = f"N{i}"
            node_ids[node['id']] = node_id
            label = node.get('label', node['id'])
            mermaid += f"    {node_id}[{label}]\n"
        
        # Add edges
        for edge in edges[:50]:  # Limit to 50 edges for readability
            source_id = node_ids.get(edge['source'])
            target_id = node_ids.get(edge['target'])
            if source_id and target_id:
                mermaid += f"    {source_id} --> {target_id}\n"
        
        return mermaid
    
    def _create_domain_model_mermaid(self, domain_model: Dict[str, Any]) -> str:
        """Create Mermaid diagram for domain model."""
        mermaid = "classDiagram\n"
        mermaid += "    %% Domain Model\n\n"
        
        entities = domain_model.get('entities', [])
        relationships = domain_model.get('relationships', [])
        
        # Add entities
        for entity in entities:
            entity_name = entity['name']
            mermaid += f"    class {entity_name}\n"
        
        # Add relationships
        for rel in relationships:
            from_entity = rel['from']
            to_entity = rel['to']
            rel_type = rel.get('type', 'association')
            
            if rel_type == 'inheritance':
                mermaid += f"    {from_entity} <|-- {to_entity}\n"
            elif rel_type == 'composition':
                mermaid += f"    {from_entity} *-- {to_entity}\n"
            else:
                mermaid += f"    {from_entity} --> {to_entity}\n"
        
        return mermaid
    
    def _try_generate_png(self, architecture: Dict[str, Any], filename: str):
        """Try to generate PNG using available tools."""
        try:
            import graphviz
            
            dot = graphviz.Digraph(comment='System Architecture')
            dot.attr(rankdir='TB')
            
            components = architecture.get('components', [])
            
            for component in components:
                dot.node(component['name'], component['name'])
            
            for component in components:
                for dep in component.get('dependencies', []):
                    dep_name = os.path.basename(dep)
                    dot.edge(component['name'], dep_name)
            
            output_path = os.path.join(self.output_dir, filename.replace('.png', ''))
            dot.render(output_path, format='png', cleanup=True)
            
            logger.info(f"PNG diagram saved to {output_path}.png")
            
        except ImportError:
            logger.info("Graphviz not available, skipping PNG generation")
        except Exception as e:
            logger.warning(f"Could not generate PNG: {e}")
