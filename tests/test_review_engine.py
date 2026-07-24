"""
测试文件 - AI Code Review
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../src'))

from config import Config
from review_engine import ReviewEngine

def test_config_load():
    """测试配置加载"""
    config = Config()
    assert config.MODEL is not None
    assert config.MAX_TOKENS > 0
    print("✓ 配置加载测试通过")

def test_rules_load():
    """测试规则加载"""
    config = Config()
    rules = config.load_rules('../rules.yaml')
    assert 'security' in rules
    assert 'code_style' in rules
    assert rules['security']['enabled'] == True
    print("✓ 规则加载测试通过")

def test_default_rules():
    """测试默认规则"""
    config = Config()
    rules = config.get_default_rules()
    assert len(rules) == 4
    assert 'security' in rules
    assert 'performance' in rules
    print("✓ 默认规则测试通过")

def test_prompt_generation():
    """测试提示词生成"""
    config = Config()
    engine = ReviewEngine(config)
    rules = config.get_default_rules()
    code = "def hello():\n    print('Hello')"
    prompt = engine.generate_prompt(code, "test.py", rules)
    
    assert "审查规则" in prompt
    assert "安全检查" in prompt
    assert "代码风格" in prompt
    assert "test.py" in prompt
    print("✓ 提示词生成测试通过")

def test_review_file():
    """测试文件审查"""
    config = Config()
    engine = ReviewEngine(config)
    rules = config.get_default_rules()
    
    # 创建临时测试文件
    test_file = 'test_temp.py'
    with open(test_file, 'w') as f:
        f.write("def add(a, b):\n    return a + b")
    
    # 模拟审查（不实际调用API）
    result = engine.review_file(test_file, rules)
    os.remove(test_file)
    
    # 如果有API Key，检查返回结果；否则跳过
    if config.ANTHROPIC_API_KEY:
        assert result is not None
        print("✓ 文件审查测试通过")
    else:
        print("⚠ API Key未配置，跳过文件审查测试")

if __name__ == "__main__":
    print("Running tests...\n")
    
    test_config_load()
    test_rules_load()
    test_default_rules()
    test_prompt_generation()
    test_review_file()
    
    print("\n✓ 所有测试完成")
