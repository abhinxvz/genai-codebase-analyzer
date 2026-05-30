import os
from pathlib import Path
from typing import Dict, List, Any
import tree_sitter
from tree_sitter import Language, Parser

from ..utils.logger import setup_logger

logger = setup_logger(__name__)


class CodebaseParser:
    
    LANGUAGE_EXTENSIONS = {
        'c': ['.c', '.h'],
        'cpp': ['.cpp', '.cc', '.cxx', '.hpp', '.hh', '.hxx'],
        'java': ['.java']
    }
    
    def __init__(self, language: str):
        self.language = language.lower()
        self.parser = Parser()
        self._setup_language()
        
    def _setup_language(self):
        try:
            logger.info(f"Setting up {self.language} parser")
        except Exception as e:
            logger.warning(f"Could not load Tree-sitter language: {e}")
    
    def parse_directory(self, directory_path: str) -> Dict[str, Any]:
        directory = Path(directory_path)
        parsed_files = []
        
        extensions = self.LANGUAGE_EXTENSIONS.get(self.language, [])
        
        logger.info(f"Scanning directory: {directory}")
        
        for ext in extensions:
            files = list(directory.rglob(f"*{ext}"))
            logger.info(f"Found {len(files)} {ext} files")
            
            for file_path in files:
                try:
                    parsed_file = self.parse_file(str(file_path))
                    if parsed_file:
                        parsed_files.append(parsed_file)
                except Exception as e:
                    logger.error(f"Error parsing {file_path}: {e}")
        
        return {
            'language': self.language,
            'root_path': str(directory),
            'total_files': len(parsed_files),
            'files': parsed_files
        }
    
    def parse_file(self, file_path: str) -> Dict[str, Any]:
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                source_code = f.read()
            
            file_info = {
                'path': file_path,
                'name': os.path.basename(file_path),
                'size': len(source_code),
                'lines': source_code.count('\n') + 1,
                'source': source_code,
                'functions': self._extract_functions(source_code),
                'classes': self._extract_classes(source_code),
                'imports': self._extract_imports(source_code),
                'includes': self._extract_includes(source_code)
            }
            
            logger.debug(f"Parsed {file_path}: {file_info['lines']} lines")
            return file_info
            
        except Exception as e:
            logger.error(f"Failed to parse {file_path}: {e}")
            return None
    
    def _extract_functions(self, source_code: str) -> List[Dict[str, Any]]:
        functions = []
        
        lines = source_code.split('\n')
        for i, line in enumerate(lines):
            line = line.strip()
            
            if self.language in ['c', 'cpp']:
                if '(' in line and ')' in line and '{' in line:
                    if not line.startswith('//') and not line.startswith('/*'):
                        functions.append({
                            'name': self._extract_function_name(line),
                            'line': i + 1,
                            'signature': line
                        })
            elif self.language == 'java':
                if ('public' in line or 'private' in line or 'protected' in line) and '(' in line:
                    functions.append({
                        'name': self._extract_function_name(line),
                        'line': i + 1,
                        'signature': line
                    })
        
        return functions
    
    def _extract_classes(self, source_code: str) -> List[Dict[str, Any]]:
        classes = []
        
        lines = source_code.split('\n')
        for i, line in enumerate(lines):
            line = line.strip()
            
            if self.language in ['cpp', 'java']:
                if line.startswith('class ') or ' class ' in line:
                    class_name = line.split('class ')[1].split()[0].rstrip('{:')
                    classes.append({
                        'name': class_name,
                        'line': i + 1
                    })
        
        return classes
    
    def _extract_imports(self, source_code: str) -> List[str]:
        imports = []
        
        if self.language == 'java':
            lines = source_code.split('\n')
            for line in lines:
                line = line.strip()
                if line.startswith('import '):
                    imports.append(line)
        
        return imports
    
    def _extract_includes(self, source_code: str) -> List[str]:
        includes = []
        
        if self.language in ['c', 'cpp']:
            lines = source_code.split('\n')
            for line in lines:
                line = line.strip()
                if line.startswith('#include'):
                    includes.append(line)
        
        return includes
    
    def _extract_function_name(self, signature: str) -> str:
        try:
            parts = signature.split('(')[0].strip().split()
            return parts[-1] if parts else 'unknown'
        except:
            return 'unknown'
