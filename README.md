# AI Code Review

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

基于大语言模型的智能代码审查工具，支持多语言代码审查、自定义审查规则、批量审查等功能。

## ✨ 特性

- 🤖 **AI 驱动**：基于 Claude 大模型进行深度代码分析
- 📋 **自定义规则**：支持 YAML 配置自定义审查规则
- 🔍 **多语言支持**：Python、JavaScript、TypeScript、Go、Java
- 📁 **批量审查**：支持单文件和整个目录的批量审查
- 📝 **结构化输出**：生成详细的审查报告，包含问题位置、严重程度和修复建议
- 🔧 **命令行工具**：提供便捷的 CLI 接口

## 🚀 快速开始

### 环境要求

- Python 3.8+
- pip

### 安装依赖

```bash
pip install -r requirements.txt
```

### 配置 API Key

创建 `.env` 文件：

```bash
# .env 文件内容
ANTHROPIC_API_KEY=your-api-key-here
ANTHROPIC_BASE_URL=https://api.anthropic.com/v1
MODEL=claude-3-sonnet-20240229
MAX_TOKENS=4096
TEMPERATURE=0.1
```

### 基本使用

```bash
# 审查单个文件
python src/main.py -f examples/sample_code.py

# 审查整个目录
python src/main.py -d src/

# 将审查结果保存到文件
python src/main.py -f examples/sample_code.py -o report.md

# 查看当前审查规则
python src/main.py --list-rules
```

## 📖 使用指南

### 命令行参数

| 参数 | 描述 | 默认值 |
|------|------|--------|
| `-f, --file` | 要审查的文件路径 | 无 |
| `-d, --directory` | 要审查的目录路径 | 无 |
| `-r, --rules` | 审查规则文件路径 | rules.yaml |
| `-o, --output` | 输出文件路径 | 无 |
| `--list-rules` | 列出当前审查规则 | 无 |
| `--version` | 显示版本信息 | 无 |

### 自定义审查规则

编辑 `rules.yaml` 文件自定义审查规则：

```yaml
security:
  name: 安全检查
  enabled: true
  checks:
    - SQL注入漏洞
    - XSS跨站脚本
    - 敏感信息泄露

code_style:
  name: 代码风格
  enabled: true
  checks:
    - 命名规范
    - 代码格式
    - 注释完整性
```

## 🏗️ 项目结构

```
ai-code-review/
├── src/
│   ├── main.py          # 命令行入口
│   ├── review_engine.py # 审查引擎
│   └── config.py        # 配置管理
├── examples/            # 示例代码
├── tests/               # 测试文件
├── rules.yaml           # 审查规则配置
├── requirements.txt     # 依赖列表
├── .gitignore           # Git 忽略文件
├── LICENSE              # 许可证
└── README.md            # 项目说明
```

## 🧪 审查规则

| 类别 | 检查项 |
|------|--------|
| 🔒 安全检查 | SQL注入、XSS、敏感信息泄露、硬编码密钥、不安全文件操作 |
| 🎨 代码风格 | 命名规范、代码格式、注释完整性、函数复杂度、重复代码 |
| ⚡ 性能优化 | 时间复杂度、内存使用、数据库查询优化、缓存使用 |
| ✅ 最佳实践 | 错误处理、日志记录、单元测试、文档字符串、类型提示 |

## 📝 示例输出

```markdown
## 📊 审查概览
- 问题总数: 5
- 严重问题: 1
- 中等问题: 2
- 建议优化: 2

## 🔍 详细审查

### 问题 1: SQL注入漏洞
- 位置: 第25行
- 严重程度: 严重
- 描述: 直接将用户输入拼接到SQL语句中
- 修复建议: 使用参数化查询或ORM框架
```

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE)

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📧 联系方式

如有问题或建议，请提交 Issue。
