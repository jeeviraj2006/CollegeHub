#!/usr/bin/env python3
"""
Script to help split main.dart into smaller organized files.
This script analyzes and extracts classes from main.dart.
"""

import re
import os

def extract_class_blocks(filepath):
    """Extract all class definitions and their content from a Dart file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all class declarations
    class_pattern = r'class\s+(\w+)\s+(?:extends|implements|with|\{)'
    matches = list(re.finditer(class_pattern, content))
    
    classes = {}
    for i, match in enumerate(matches):
        class_name = match.group(1)
        start_pos = match.start()
        
        # Find the end of this class (next class or end of file)
        if i < len(matches) - 1:
            end_pos = matches[i + 1].start()
        else:
            end_pos = len(content)
        
        class_content = content[start_pos:end_pos].strip()
        classes[class_name] = {
            'content': class_content,
            'start_line': content[:start_pos].count('\n') + 1,
            'end_line': content[:end_pos].count('\n') + 1
        }
    
    return classes

if __name__ == '__main__':
    main_dart = 'lib/main.dart'
    
    if not os.path.exists(main_dart):
        print(f"Error: {main_dart} not found")
        exit(1)
    
    classes = extract_class_blocks(main_dart)
    
    print(f"Found {len(classes)} classes:")
    for name, info in sorted(classes.items(), key=lambda x: x[1]['start_line']):
        print(f"  {name:40} Lines {info['start_line']:5}-{info['end_line']:5}")

