#!/usr/bin/env python3
import argparse
import os
from config import Config
from review_engine import ReviewEngine

def main():
    parser = argparse.ArgumentParser(description="AI Code Review - 基于大语言模型的代码审查工具")
    parser.add_argument("-f", "--file", help="要审查的文件路径")
    parser.add_argument("-d", "--directory", help="要审查的目录路径")
    parser.add_argument("-r", "--rules", default="rules.yaml", help="审查规则文件路径")
    parser.add_argument("-o", "--output", help="输出文件路径")
    parser.add_argument("--list-rules", action="store_true", help="列出当前审查规则")
    parser.add_argument("--version", action="version", version="AI Code Review v1.0.0")
    
    args = parser.parse_args()
    
    config = Config()
    engine = ReviewEngine(config)
    rules = config.load_rules(args.rules)
    
    if args.list_rules:
        print("当前审查规则:")
        for category, details in rules.items():
            status = "✅" if details.get("enabled", True) else "❌"
            print(f"\n{status} {details['name']}:")
            for check in details["checks"]:
                print(f"  - {check}")
        return
    
    if not args.file and not args.directory:
        print("错误: 请指定要审查的文件或目录 (-f 或 -d)")
        parser.print_help()
        return
    
    results = []
    
    if args.file:
        if os.path.exists(args.file):
            print(f"正在审查文件: {args.file}")
            result = engine.review_file(args.file, rules)
            if result:
                results.append(f"# {args.file}\n\n{result}")
                print(result)
            else:
                print("审查失败")
        else:
            print(f"错误: 文件不存在 - {args.file}")
    
    if args.directory:
        if os.path.exists(args.directory):
            for filename in os.listdir(args.directory):
                filepath = os.path.join(args.directory, filename)
                if os.path.isfile(filepath) and filename.endswith(('.py', '.js', '.ts', '.go', '.java')):
                    print(f"\n正在审查文件: {filepath}")
                    result = engine.review_file(filepath, rules)
                    if result:
                        results.append(f"# {filepath}\n\n{result}")
                        print(result)
                    else:
                        print("审查失败")
        else:
            print(f"错误: 目录不存在 - {args.directory}")
    
    if args.output and results:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write("\n\n---\n\n".join(results))
        print(f"\n审查报告已保存到: {args.output}")

if __name__ == "__main__":
    main()
