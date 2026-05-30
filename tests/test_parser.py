"""
Unit tests for code parser module.
"""

import pytest
import os
import tempfile
from pathlib import Path

from src.parsers.code_parser import CodebaseParser


class TestCodebaseParser:
    """Test cases for CodebaseParser."""
    
    def test_parser_initialization(self):
        """Test parser initialization."""
        parser = CodebaseParser(language='cpp')
        assert parser.language == 'cpp'
    
    def test_parse_cpp_file(self):
        """Test parsing a C++ file."""
        # Create temporary C++ file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.cpp', delete=False) as f:
            f.write("""
#include <iostream>

class MyClass {
public:
    void myMethod() {
        std::cout << "Hello" << std::endl;
    }
};

int main() {
    MyClass obj;
    obj.myMethod();
    return 0;
}
""")
            temp_file = f.name
        
        try:
            parser = CodebaseParser(language='cpp')
            result = parser.parse_file(temp_file)
            
            assert result is not None
            assert result['name'] == os.path.basename(temp_file)
            assert result['lines'] > 0
            assert len(result['classes']) > 0
            assert len(result['functions']) > 0
        finally:
            os.unlink(temp_file)
    
    def test_parse_java_file(self):
        """Test parsing a Java file."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.java', delete=False) as f:
            f.write("""
import java.util.List;

public class MyClass {
    private String name;
    
    public void myMethod() {
        System.out.println("Hello");
    }
    
    public static void main(String[] args) {
        MyClass obj = new MyClass();
        obj.myMethod();
    }
}
""")
            temp_file = f.name
        
        try:
            parser = CodebaseParser(language='java')
            result = parser.parse_file(temp_file)
            
            assert result is not None
            assert len(result['classes']) > 0
            assert len(result['imports']) > 0
        finally:
            os.unlink(temp_file)
    
    def test_parse_directory(self):
        """Test parsing a directory."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Create test files
            test_file1 = os.path.join(temp_dir, 'test1.cpp')
            test_file2 = os.path.join(temp_dir, 'test2.cpp')
            
            with open(test_file1, 'w') as f:
                f.write('int main() { return 0; }')
            
            with open(test_file2, 'w') as f:
                f.write('void foo() {}')
            
            parser = CodebaseParser(language='cpp')
            result = parser.parse_directory(temp_dir)
            
            assert result['total_files'] == 2
            assert result['language'] == 'cpp'
            assert len(result['files']) == 2


if __name__ == '__main__':
    pytest.main([__file__])
