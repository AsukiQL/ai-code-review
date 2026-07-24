import os
from dotenv import load_dotenv
import yaml

load_dotenv()

class Config:
    def __init__(self):
        self.ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
        self.ANTHROPIC_BASE_URL = os.getenv("ANTHROPIC_BASE_URL", "https://api.anthropic.com/v1")
        self.MODEL = os.getenv("MODEL", "claude-3-sonnet-20240229")
        self.MAX_TOKENS = int(os.getenv("MAX_TOKENS", 4096))
        self.TEMPERATURE = float(os.getenv("TEMPERATURE", 0.1))
        
    def load_rules(self, rules_file: str = "rules.yaml") -> dict:
        """Load review rules from YAML file"""
        if os.path.exists(rules_file):
            with open(rules_file, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        return self.get_default_rules()
    
    def get_default_rules(self) -> dict:
        """Return default review rules"""
        return {
            "security": {
                "name": "安全检查",
                "enabled": True,
                "checks": [
                    "SQL注入漏洞",
                    "XSS跨站脚本",
                    "敏感信息泄露",
                    "硬编码密钥",
                    "不安全的文件操作"
                ]
            },
            "code_style": {
                "name": "代码风格",
                "enabled": True,
                "checks": [
                    "命名规范",
                    "代码格式",
                    "注释完整性",
                    "函数复杂度",
                    "重复代码"
                ]
            },
            "performance": {
                "name": "性能优化",
                "enabled": True,
                "checks": [
                    "时间复杂度",
                    "内存使用",
                    "数据库查询优化",
                    "缓存使用"
                ]
            },
            "best_practices": {
                "name": "最佳实践",
                "enabled": True,
                "checks": [
                    "错误处理",
                    "日志记录",
                    "单元测试",
                    "文档字符串",
                    "类型提示"
                ]
            }
        }
