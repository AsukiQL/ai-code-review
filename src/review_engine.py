import requests
import json
from typing import Dict, List, Optional
from config import Config

class ReviewEngine:
    def __init__(self, config: Config):
        self.config = config
        self.headers = {
            "Content-Type": "application/json",
            "x-api-key": self.config.ANTHROPIC_API_KEY,
            "anthropic-version": "2023-06-01"
        }
    
    def generate_prompt(self, code: str, filename: str, rules: dict) -> str:
        """Generate review prompt for LLM"""
        rules_text = ""
        for category, details in rules.items():
            if details.get("enabled", True):
                rules_text += f"\n{details['name']}:\n"
                for check in details["checks"]:
                    rules_text += f"  - {check}\n"
        
        prompt = f"""你是一位资深的代码审查专家。请仔细审查以下代码，按照指定的审查规则进行分析。

文件名: {filename}

审查规则:
{rules_text}

代码内容:
```python
{code}
```

请按照以下格式输出审查结果：

## 📊 审查概览
- 问题总数: X
- 严重问题: X
- 中等问题: X
- 建议优化: X

## 🔍 详细审查
对于每个发现的问题，请提供：
1. 问题位置（行号）
2. 问题描述
3. 严重程度（严重/中等/建议）
4. 修复建议

请确保分析全面、专业，并且给出具体可行的修复建议。
"""
        return prompt
    
    def send_request(self, prompt: str) -> Optional[str]:
        """Send request to LLM API"""
        try:
            data = {
                "model": self.config.MODEL,
                "max_tokens": self.config.MAX_TOKENS,
                "temperature": self.config.TEMPERATURE,
                "messages": [
                    {"role": "user", "content": prompt}
                ]
            }
            
            response = requests.post(
                f"{self.config.ANTHROPIC_BASE_URL}/messages",
                headers=self.headers,
                json=data,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["content"][0]["text"]
            else:
                print(f"API Error: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            print(f"Request Error: {str(e)}")
            return None
    
    def review_code(self, code: str, filename: str, rules: dict) -> Optional[str]:
        """Review code using LLM"""
        prompt = self.generate_prompt(code, filename, rules)
        return self.send_request(prompt)
    
    def review_file(self, filepath: str, rules: dict) -> Optional[str]:
        """Review code from file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                code = f.read()
            
            filename = filepath.split(os.sep)[-1]
            return self.review_code(code, filename, rules)
            
        except Exception as e:
            print(f"Error reading file: {str(e)}")
            return None

import os
