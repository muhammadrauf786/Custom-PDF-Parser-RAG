import re
import json
from typing import Dict, Any, List

class DocumentParser:
    def __init__(self):
        self.header_pattern = re.compile(r'^(#{1,6})\s+(.*)')
        
    def parse(self, text: str) -> Dict[str, Any]:
        """
        Parses a markdown-like text document into metadata and sections.
        """
        lines = text.split('\n')
        metadata = {}
        sections = []
        
        current_section_title = "General"
        current_section_content = []
        
        in_frontmatter = False
        frontmatter_lines = []
        
        idx = 0
        
        # Check for YAML frontmatter
        if lines and lines[0].strip() == '---':
            in_frontmatter = True
            idx = 1
            while idx < len(lines):
                if lines[idx].strip() == '---':
                    in_frontmatter = False
                    idx += 1
                    break
                frontmatter_lines.append(lines[idx])
                idx += 1
                
            # Naive parse frontmatter as key: value
            for fm_line in frontmatter_lines:
                if ':' in fm_line:
                    k, v = fm_line.split(':', 1)
                    metadata[k.strip()] = v.strip()

        # Parse sections
        while idx < len(lines):
            line = lines[idx]
            match = self.header_pattern.match(line)
            if match:
                # Save previous section if it has content
                if current_section_content or current_section_title != "General":
                    sections.append({
                        "title": current_section_title,
                        "content": "\n".join(current_section_content).strip()
                    })
                current_section_title = match.group(2).strip()
                current_section_content = []
            else:
                current_section_content.append(line)
            idx += 1
            
        # Add the last section
        if current_section_content or current_section_title != "General":
            sections.append({
                "title": current_section_title,
                "content": "\n".join(current_section_content).strip()
            })
            
        return {
            "metadata": metadata,
            "sections": sections
        }

if __name__ == "__main__":
    sample_doc = \"\"\"---
title: Sample RAG Document
author: AI Engineer
---
# Introduction
This is a sample document meant to be parsed.

# Details
Here we have some more information.
It spans multiple lines.
\"\"\"
    
    parser = DocumentParser()
    result = parser.parse(sample_doc)
    print(json.dumps(result, indent=2))
