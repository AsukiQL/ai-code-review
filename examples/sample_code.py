"""
示例代码 - 包含一些常见问题的Python代码
用于演示AI代码审查工具的功能
"""

def login(username, password):
    """用户登录函数"""
    # 安全问题：SQL注入风险
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    execute_sql(query)
    
    # 安全问题：硬编码密钥
    secret_key = "my_secret_key_123"
    token = generate_token(username, secret_key)
    
    return token

def process_data(data):
    """处理数据"""
    result = []
    for item in data:
        if item['status'] == 'active':
            # 性能问题：重复计算
            value = item['price'] * 1.1
            if value > 100:
                value = item['price'] * 1.1 * 0.9
            result.append(value)
    return result

def calculate_average(numbers):
    """计算平均值"""
    # 错误处理：未处理空列表
    return sum(numbers) / len(numbers)

# 代码风格：缺少类型提示和文档字符串
def get_user_info(user_id):
    user = db.query("SELECT * FROM users WHERE id=" + str(user_id))
    return user

# 全局变量使用
global_config = {
    'api_key': 'sk-abc123',
    'timeout': 30
}

class UserService:
    def __init__(self):
        self.db = DatabaseConnection()
    
    # 缺少错误处理
    def get_users(self, limit=10):
        return self.db.query(f"SELECT * FROM users LIMIT {limit}")
    
    # 复杂函数：超过建议的复杂度
    def process_user_data(self, user_data):
        results = []
        for user in user_data:
            if user.get('active', False):
                if user.get('age', 0) >= 18:
                    if user.get('country') == 'CN':
                        processed = {
                            'id': user['id'],
                            'name': user['name'].upper(),
                            'score': user.get('score', 0) * 2
                        }
                        results.append(processed)
        return results
