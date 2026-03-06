# 代码开发任务指南

## 核心原则：低耦合高内聚

代码任务应遵循模块化设计，便于维护、测试和并行开发。

---

## 开发流程

### 1. 需求文档（必须先有）

**任何代码开发任务开始前，必须有明确的需求文档。**

需求文档应包含：
- **功能描述**：这个模块要解决什么问题
- **输入/输出**：明确的接口定义
- **约束条件**：性能、安全、兼容性要求
- **验收标准**：什么算完成

**示例：**
```markdown
# 用户认证模块需求文档

## 功能描述
实现用户登录、注册、Token管理功能。

## 接口定义
| 接口 | 输入 | 输出 | 异常 |
|------|------|------|------|
| login | username, password | Token | AuthError |
| register | username, password | User | ValidationError |
| validate_token | token | UserInfo | TokenExpiredError |

## 约束条件
- 密码必须使用 bcrypt 加密
- Token 使用 JWT 格式，有效期 24 小时
- 登录失败 5 次后锁定账户 15 分钟

## 验收标准
- [ ] 所有接口单元测试通过
- [ ] 密码加密验证通过
- [ ] Token 过期机制验证通过
```

### 2. 对照开发

开发过程中严格对照需求文档：
- 每实现一个功能，对照需求检查
- 接口必须符合文档定义
- 约束条件必须满足

### 3. 验收验证

完成后对照验收标准逐一验证。

---

## 任务拆分策略

### ✅ 好的做法：模块化拆分

```javascript
// 独立模块，职责单一
sessions_spawn({
  task: "实现用户认证模块 - 仅包含登录/注册/Token生成",
  label: "auth-module"
})

sessions_spawn({
  task: "实现订单管理模块 - 仅包含CRUD操作",
  label: "order-module",
  dependencies: ["auth-module"]  // 依赖明确的接口
})

sessions_spawn({
  task: "实现支付接口模块 - 对接第三方支付",
  label: "payment-module",
  dependencies: ["auth-module", "order-module"]
})
```

**优势：**
- 模块独立，一处失败不影响全局
- 可并行开发，提高效率
- 接口清晰，便于测试
- 超时后只需重启单个模块

### ❌ 避免的做法：大而全

```javascript
// 范围过大，难以管理
sessions_spawn({
  task: "实现完整的电商系统后端",
  label: "backend-all"
})
```

**问题：**
- 代码量过大，容易超时
- 一处错误，全部重来
- 难以并行开发
- 维护困难

---

## 模块设计原则

### 1. 单一职责
每个模块只做一件事，做好一件事。

```
✅ 用户认证模块：登录、注册、Token管理
❌ 用户模块：登录、注册、用户资料、用户订单、用户消息...
```

### 2. 清晰接口
模块间通过明确的接口通信，隐藏内部实现。

```python
# 好的接口设计
class AuthModule:
    def login(self, username: str, password: str) -> Token:
        """返回Token或抛出认证错误"""
        pass
    
    def validate_token(self, token: str) -> UserInfo:
        """验证Token有效性"""
        pass

# 其他模块只依赖这个接口
class OrderModule:
    def __init__(self, auth: AuthModule):
        self.auth = auth
    
    def create_order(self, token: str, items: List[Item]):
        user = self.auth.validate_token(token)  # 只使用接口
        # ...
```

### 3. 依赖注入
通过参数传入依赖，不要硬编码。

```python
# ✅ 依赖注入
def process_order(auth_service, payment_service, order_data):
    user = auth_service.validate(order_data.token)
    payment_service.charge(user, order_data.amount)

# ❌ 硬编码依赖
def process_order(order_data):
    user = AuthService().validate(order_data.token)  # 难以测试和替换
    PaymentService().charge(user, order_data.amount)
```

### 4. 错误隔离
模块内部错误不应影响其他模块。

```python
# 使用异常边界隔离错误
try:
    result = module.process()
except ModuleError as e:
    # 记录错误，返回默认值或优雅降级
    logger.error(f"Module {module.name} failed: {e}")
    result = default_result
```

---

## 接口定义规范

启动子代理时，**先提供需求文档，再明确定义模块接口**：

```javascript
sessions_spawn({
  task: `
## 需求文档

### 功能描述
实现用户认证模块，支持登录、注册、Token管理。

### 约束条件
- 密码必须使用 bcrypt 加密，cost factor = 12
- Token 使用 JWT 格式，HS256 算法
- Token 有效期 24 小时，支持刷新

### 验收标准
- [ ] 单元测试覆盖率 > 80%
- [ ] 登录接口响应时间 < 200ms
- [ ] 密码加密验证通过安全审计

## 接口定义

class AuthModule:
    def login(self, username: str, password: str) -> Token:
        \"\"\"用户登录，成功返回Token，失败抛出AuthError\"\"\"
        pass
    
    def register(self, username: str, password: str) -> User:
        \"\"\"用户注册，成功返回User，失败抛出ValidationError\"\"\"
        pass
    
    def validate_token(self, token: str) -> UserInfo:
        \"\"\"验证Token，有效返回UserInfo，过期抛出TokenExpiredError\"\"\"
        pass
    
    def refresh_token(self, token: str) -> Token:
        \"\"\"刷新Token，返回新的Token\"\"\"
        pass

## 数据模型

- User: {id: int, username: str, password_hash: str, created_at: datetime}
- Token: {value: str, expires_at: datetime}
- UserInfo: {id: int, username: str}
  `,
  label: "auth-module"
})
```

---

## 依赖管理

### 声明依赖
```javascript
sessions_spawn({
  task: "实现订单管理模块",
  label: "order-module",
  dependencies: ["auth-module"]  // 明确声明依赖
})
```

### 依赖检查
子代理巡检机制会自动检查依赖关系：
```
| job_id | job_name | job_status | depends_on | blocked_by |
|--------|----------|------------|------------|------------|
| subagent:xxx... | 订单模块 | 等待中 | auth-module | auth-module |
| subagent:xxx... | auth模块 | 运行中 | - | - |
```

### 依赖完成通知
```
✅ 依赖任务已完成: auth-module
➡️ 可以启动: order-module
```

---

## 测试策略

模块化设计便于单元测试：

```python
# 每个模块独立测试
class TestAuthModule:
    def test_login_success(self):
        auth = AuthModule()
        token = auth.login("user", "pass")
        assert token is not None
    
    def test_login_failure(self):
        auth = AuthModule()
        with pytest.raises(AuthError):
            auth.login("user", "wrong_pass")

# 使用Mock测试依赖
class TestOrderModule:
    def test_create_order(self):
        mock_auth = Mock()
        mock_auth.validate.return_value = User(id=1)
        
        order = OrderModule(auth=mock_auth)
        result = order.create_order(token="xxx", items=[])
        
        assert result.success
```

---

## 超时处理

模块化设计让超时处理更简单：

```
🔴 任务超时: order-module

原因分析:
- 超时类型: Token耗尽
- Token使用: 57,422 / 262,144
- 可能原因: 模块范围仍过大

建议方案:
[1] 拆分模块 - 将订单模块拆分为：订单创建、订单查询、订单状态管理
[2] 增加Token限制
[3] 简化当前模块范围
[4] 放弃任务
[5] 查看详情
```

---

## 总结

| 原则 | 说明 |
|------|------|
| 单一职责 | 一个模块只做一件事 |
| 清晰接口 | 通过接口通信，隐藏实现 |
| 依赖注入 | 通过参数传入依赖 |
| 错误隔离 | 模块错误不影响全局 |

**好处：**
- ✅ 易于维护和扩展
- ✅ 便于并行开发
- ✅ 超时后损失可控
- ✅ 测试更简单
