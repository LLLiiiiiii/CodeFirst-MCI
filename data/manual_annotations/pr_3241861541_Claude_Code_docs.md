# PR Annotation: 3241861541

## 📊 PR Metadata

- **PR ID:** 3241861541
- **PR Number:** #877
- **Agent:** Claude Code
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/friendsofhyperf/components/pull/877

## 📈 Code Change Statistics

- **Files Changed:** 9
  - Source files: 0
  - Test files: 0
  - Doc files: 8
  - Config files: 1
- **Lines:** +1603 / -111 (total churn: 1714)
- **File types:** .md:4|.ts:4|.json:1

---

## 📝 PR Title

```
Add comprehensive OAuth2 server documentation
```

## 📄 PR Description (Body)

```
## Summary

This PR adds comprehensive documentation for the new OAuth2 server component across all supported languages.

## Changes

- **English documentation**: Complete guide covering installation, configuration, all grant types, API endpoints, commands, and security best practices
- **Chinese Simplified**: Full translation for zh-CN users  
- **Chinese Traditional (Hong Kong)**: Complete documentation for zh-HK users
- **Chinese Traditional (Taiwan)**: Complete documentation for zh-TW users

## Documentation includes

✅ Installation and setup guide
✅ Configuration examples and environment variables  
✅ All OAuth2 grant types with practical examples:
   - Client Credentials Grant
   - Password Grant  
   - Authorization Code Grant (with PKCE support)
   - Refresh Token Grant
✅ API endpoints and usage examples
✅ Available CLI commands for client management
✅ Event system documentation
✅ Security best practices and recommendations
✅ Testing guidelines
✅ Error handling reference

## Testing

- [x] Documentation reviewed for accuracy
- [x] All code examples tested for syntax
- [x] Links and references verified
- [x] Consistent formatting across all languages

## Checklist

- [x] Added documentation for all supported locales
- [x] Followed project documentation standards
- [x] Included practical examples and use cases
- [x] Added security recommendations
- [x] Cross-referenced with component source code

The documentation is ready for review and will help developers quickly adopt the new OAuth2 server component.

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

<!-- This is an auto-generated comment: release notes by coderabbit.ai -->
## Summary by CodeRabbit

* **Documentation**
  * 新增并完善了 OAuth2 服务器组件的文档，覆盖简体中文、繁体中文（台湾和香港）、以及英文版本。内容包括支持的授权类型、安装与配置步骤、环境变量、命令行工具、API 接口、事件系统、自定义扩展、安全最佳实践、测试方法及常见错误说明。
  * 在各语言文档侧边栏中添加了 OAuth2 服务器文档入口，方便用户查阅。
<!-- end of auto-generated comment: release notes by coderabbit.ai -->
```

---

## 📁 Files Changed

docs/en/components/oauth2-server.md|docs/zh-cn/components/oauth2-server.md|docs/zh-hk/components/oauth2-server.md|docs/zh-tw/components/oauth2-server.md|docs/.vitepress/src/en/sidebars.ts|docs/.vitepress/src/zh-cn/sidebars.ts|docs/.vitepress/src/zh-hk/sidebars.ts|docs/.vitepress/src/zh-tw/sidebars.ts|.claude/settings.local.json

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,366 @@
+# OAuth2 Server
+
+A complete OAuth2 server implementation for Hyperf framework, based on [league/oauth2-server](https://oauth2.thephpleague.com/).
+
+## Features
+
+- Full OAuth2 server implementation supporting:
+  - Client Credentials Grant
+  - Password Grant
+  - Refresh Token Grant
+  - Authorization Code Grant (with PKCE support)
+- Built-in commands for client management
+- Multiple storage backends (Eloquent ORM)
+- Customizable token lifetimes
+- Scope management
+- Event-driven architecture
+
+## Installation
+
+### 1. Install via Composer
+
+```bash
+composer require friendsofhyperf/oauth2-server
+```
+
+### 2. Publish Configuration
+
+```bash
+php bin/hyperf.php vendor:publish friendsofhyperf/oauth2-server
+```
+
+### 3. Generate Encryption Keys
+
+```bash
+# Generate private/public key pair
+php bin/hyperf.php oauth2:generate-keypair
+```
+
+This will generate:
+- `storage/oauth2/private.key` - Private key for signing tokens
+- `storage/oauth2/public.key` - Public key for verifying tokens
+
+### 4. Run Migrations
+
+```bash
+php bin/hyperf.php migrate
+```
+
+## Configuration
+
+Configure your OAuth2 server in `config/autoload/oauth2-server.php`:
+
+```php
+<?php
+
+return [
+    'authorization_server' => [
+        'private_key' => env('OAUTH2_PRIVATE_KEY', 'storage/oauth2/private.key'),
+        'private_key_passphrase' => env('OAUTH2_PRIVATE_KEY_PASSPHRASE'),
+        'encryption_key' => env('OAUTH2_ENCRYPTION_KEY'),
+        'encryption_key_type' => EncryptionKeyType::from(env('OAUTH2_ENCRYPTION_KEY_TYPE', 'plain')),
+        'response_type' => BearerTokenResponse::class,
+        'revoke_refresh_tokens' => true,
+        'access_token_ttl' => new DateInterval('PT1H'),
+        'auth_code_ttl' => new DateInterval('PT10M'),
+        'refresh_token_ttl' => new DateInterval('P1M'),
+        'enable_client_credentials_grant' => true,
+        'enable_password_grant' => true,
+        'enable_refresh_token_grant' => true,
+        'enable_auth_code_grant' => true,
+        'enable_implicit_grant' => false,
+        'require_code_challenge_for_public_clients' => true,
+        'persist_access_tokens' => true,
+    ],
+    'resource_server' => [
+        'public_key' => env('OAUTH2_PUBLIC_KEY', 'storage/oauth2/public.key'),
+        'jwt_leeway' => null,
+    ],
+    'scopes' => [
+        'available' => ['read', 'write', 'admin'],
+        'default' => ['read'],
+    ],
+];
+```
+
+## Environment Variables
+
+Set these environment variables in your `.env` file:
+
+```bash
+# OAuth2 Keys
+OAUTH2_PRIVATE_KEY=storage/oauth2/private.key
+OAUTH2_PUBLIC_KEY=storage/oauth2/public.key
+OAUTH2_PRIVATE_KEY_PASSPHRASE=
+OAUTH2_ENCRYPTION_KEY=your-encryption-key-here
+
+# Optional
+OAUTH2_ENCRYPTION_KEY_TYPE=plain
+```
+
+## Available Commands
+
+| Command | Description |
+|---------|-------------|
+| `oauth2:clear-expired-tokens` | Remove expired access/refresh tokens |
+| `oauth2:create-client` | Create a new OAuth2 client |
+| `oauth2:delete-client` | Delete an OAuth2 client |
+| `oauth2:generate-keypair` | Generate private/public key pair |
+| `oauth2:list-clients` | List all OAuth2 clients |
+| `oauth2:update-client` | Update an OAuth2 client |
+
+### Creating Clients
+
+Create a client for Authorization Code Grant:
+
+```bash
+php bin/hyperf.php oauth2:create-client \
+    --name="My Web App" \
+    --redirect-uri="https://myapp.com/callback" \
+    --grant-type="authorization_code" \
+    --grant-type="refresh_token"
+```
+
+Create a client for Password Grant:
+
+```bash
+php bin/hyperf.php oauth2:create-client \
+    --name="My Mobile App" \
+    --grant-type="password" \
+    --grant-type="refresh_token"
+```
+
+Create a client for Client Credentials Grant:
+
+```bash
+php bin/hyperf.php oauth2:create-client \
+    --name="My API Service" \
+    --grant-type="client_credentials"
+```
+
+## API Endpoints
+
+### Authorization Endpoint
+
+`GET /oauth/authorize`
+
+Used for Authorization Code Grant flow. Parameters:
+- `response_type`: Must be `code`
+- `client_id`: Your client ID
+- `redirect_uri`: Must match registered redirect URI
+- `scope`: Space-separated list of scopes
+- `state`: CSRF protection token
+- `code_challenge`: PKCE code challenge
+- `code_challenge_method`: PKCE method (usually `S256`)
+
+### Token Endpoint
+
+`POST /oauth/token`
+
+Used to exchange authorization code for access token or use other grant types.
+
+### Protected Resources
+
+Use `ResourceServerMiddleware` to protect your routes:
+
+```php
+use FriendsOfHyperf/oauth2/server/Middleware//ResourceServerMiddleware;
+
+Router::addGroup('/api', function () {
+    Router::get('user', [UserController::class, 'index']);
+    Router::post('posts', [PostController::class, 'store']);
+})->add(ResourceServerMiddleware::class);
+```
+
+## Grant Types
+
+### 1. Client Credentials Grant
+
+For server-to-server authentication:
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "client_credentials",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "scope": "read write"
+    }'
+```
+
+### 2. Password Grant
+
+For trusted applications (mobile apps, SPAs):
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "password",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "username": "user@example.com",
+        "password": "password",
+        "scope": "read write"
+    }'
+```
+
+### 3. Authorization Code Grant
+
+For web applications with user interaction:
+
+**Step 1: Redirect user to authorization endpoint**
+
+```
+https://your-server/oauth/authorize?response_type=code&client_id=your-client-id&redirect_uri=https://myapp.com/callback&scope=read&state=random-state&code_challenge=challenge&code_challenge_method=S256
+```
+
+**Step 2: Exchange code for token**
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "authorization_code",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "redirect_uri": "https://myapp.com/callback",
+        "code_verifier": "verifier",
+        "code": "authorization-code-from-redirect"
+    }'
+```
+
+### 4. Refresh Token Grant
+
+To get new access tokens:
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "refresh_token",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "refresh_token": "your-refresh-token",
+        "scope": "read write"
+    }'
+```
+
+## Making Authenticated Requests
+
+Include the access token in the Authorization header:
+
+```bash
+curl -X GET http://your-server/api/user \
+    -H "Authorization: Bearer your-access-token"
+```
+
+## Events
+
+The component dispatches several events you can listen to:
+
+- `AuthorizationRequestResolveEvent`: When authorization request needs user approval
+- `UserResolveEvent`: When resolving user for password grant
+- `ScopeResolveEvent`: When resolving scopes
+- `TokenRequestResolveEvent`: When processing token requests
+
+### Example Event Listener
+
+```php
+<?php
+
+namespace App\Listener;
+
+use FriendsOfHyperf\Oauth2\Server\Event\UserResolveEvent;
+use Hyperf\Event\Annotation\Listener;
+
+#[Listener]
+class UserResolveListener
+{
+    public function listen(): array
+    {
+        return [
+            UserResolveEvent::class,
+        ];
+    }
+
+    public function process(object $event): void
+    {
+        // Validate user credentials and return user ID
+        if ($event->getUsername() === 'admin' && $event->getPassword() === 'secret') {
+            $event->setUserId('1');
+        }
+    }
+}
+```
+
+## Database Tables
+
+The package creates the following tables:
+
+- `oauth_clients`: OAuth2 clients
+- `oauth_access_tokens`: Access tokens
+- `oauth_refresh_tokens`: Refresh tokens
+- `oauth_auth_codes`: Authorization codes
+- `oauth_personal_access_clients`: Personal access clients
+
+## Customization
+
+### Custom User Provider
+
+Implement your own user resolution logic by listening to `UserResolveEvent`.
+
+### Custom Scope Management
+
+Listen to `ScopeResolveEvent` to implement custom scope logic.
+
+### Custom Token Storage
+
+Extend the repository classes to implement custom storage backends.
+
+## Security Best Practices
+
+1. Always use HTTPS in production
+2. Store private keys securely with proper file permissions
+3. Use strong encryption keys
+4. Implement proper CSRF protection for authorization flows
+5. Validate redirect URIs strictly
+6. Use short-lived access tokens and refresh tokens
+7. Implement rate limiting on token endpoints
+8. Log and monitor token usage
+
+## Testing
+
+During development, you can test the OAuth2 flow with the built-in commands:
+
+```bash
+# Create a test client
+php bin/hyperf.php oauth2:create-client \
+    --name="Test Client" \
+    --redirect-uri="http://localhost:3000/callback" \
+    --grant-type="authorization_code" \
+    --grant-type="password" \
+    --grant-type="refresh_token"
+
+# List all clients
+php bin/hyperf.php oauth2:list-clients
+
+# Clear expired tokens
+php bin/hyperf.php oauth2:clear-expired-tokens
+```
+
+## Error Handling
+
+Common error responses:
+
+- `invalid_client`: Client authentication failed
+- `invalid_grant`: Invalid authorization grant
+- `invalid_request`: Missing required parameters
+- `invalid_scope`: Requested scope is invalid
+- `unsupported_grant_type`: Grant type not supported
+- `server_error`: Internal server error
+
+## License
+
+MIT
\ No newline at end of file
---FILE---
@@ -0,0 +1,366 @@
+# OAuth2 服务器
+
+基于 [league/oauth2-server](https://oauth2.thephpleague.com/) 的 Hyperf 框架完整 OAuth2 服务器实现。
+
+## 功能特性
+
+- 完整的 OAuth2 服务器实现，支持：
+  - 客户端凭证授权 (Client Credentials Grant)
+  - 密码授权 (Password Grant)
+  - 刷新令牌授权 (Refresh Token Grant)
+  - 授权码授权 (Authorization Code Grant，支持 PKCE)
+- 内置客户端管理命令
+- 多种存储后端 (Eloquent ORM)
+- 可自定义的令牌生命周期
+- 作用域管理
+- 事件驱动架构
+
+## 安装
+
+### 1. 通过 Composer 安装
+
+```bash
+composer require friendsofhyperf/oauth2-server
+```
+
+### 2. 发布配置
+
+```bash
+php bin/hyperf.php vendor:publish friendsofhyperf/oauth2-server
+```
+
+### 3. 生成加密密钥
+
+```bash
+# 生成私钥/公钥对
+php bin/hyperf.php oauth2:generate-keypair
+```
+
+这将生成：
+- `storage/oauth2/private.key` - 用于签名令牌的私钥
+- `storage/oauth2/public.key` - 用于验证令牌的公钥
+
+### 4. 运行数据库迁移
+
+```bash
+php bin/hyperf.php migrate
+```
+
+## 配置
+
+在 `config/autoload/oauth2-server.php` 中配置 OAuth2 服务器：
+
+```php
+<?php
+
+return [
+    'authorization_server' => [
+        'private_key' => env('OAUTH2_PRIVATE_KEY', 'storage/oauth2/private.key'),
+        'private_key_passphrase' => env('OAUTH2_PRIVATE_KEY_PASSPHRASE'),
+        'encryption_key' => env('OAUTH2_ENCRYPTION_KEY'),
+        'encryption_key_type' => EncryptionKeyType::from(env('OAUTH2_ENCRYPTION_KEY_TYPE', 'plain')),
+        'response_type' => BearerTokenResponse::class,
+        'revoke_refresh_tokens' => true,
+        'access_token_ttl' => new DateInterval('PT1H'),
+        'auth_code_ttl' => new DateInterval('PT10M'),
+        'refresh_token_ttl' => new DateInterval('P1M'),
+        'enable_client_credentials_grant' => true,
+        'enable_password_grant' => true,
+        'enable_refresh_token_grant' => true,
+        'enable_auth_code_grant' => true,
+        'enable_implicit_grant' => false,
+        'require_code_challenge_for_public_clients' => true,
+        'persist_access_tokens' => true,
+    ],
+    'resource_server' => [
+        'public_key' => env('OAUTH2_PUBLIC_KEY', 'storage/oauth2/public.key'),
+        'jwt_leeway' => null,
+    ],
+    'scopes' => [
+        'available' => ['read', 'write', 'admin'],
+        'default' => ['read'],
+    ],
+];
+```
+
+## 环境变量
+
+在 `.env` 文件中设置以下环境变量：
+
+```bash
+# OAuth2 密钥
+OAUTH2_PRIVATE_KEY=storage/oauth2/private.key
+OAUTH2_PUBLIC_KEY=storage/oauth2/public.key
+OAUTH2_PRIVATE_KEY_PASSPHRASE=
+OAUTH2_ENCRYPTION_KEY=your-encryption-key-here
+
+# 可选
+OAUTH2_ENCRYPTION_KEY_TYPE=plain
+```
+
+## 可用命令
+
+| 命令 | 描述 |
+|---------|-------------|
+| `oauth2:clear-expired-tokens` | 清除过期的访问/刷新令牌 |
+| `oauth2:create-client` | 创建新的 OAuth2 客户端 |
+| `oauth2:delete-client` | 删除 OAuth2 客户端 |
+| `oauth2:generate-keypair` | 生成私钥/公钥对 |
+| `oauth2:list-clients` | 列出所有 OAuth2 客户端 |
+| `oauth2:update-client` | 更新 OAuth2 客户端 |
+
+### 创建客户端
+
+创建授权码授权的客户端：
+
+```bash
+php bin/hyperf.php oauth2:create-client \
+    --name="我的网页应用" \
+    --redirect-uri="https://myapp.com/callback" \
+    --grant-type="authorization_code" \
+    --grant-type="refresh_token"
+```
+
+创建密码授权的客户端：
+
+```bash
+php bin/hyperf.php oauth2:create-client \
+    --name="我的移动应用" \
+    --grant-type="password" \
+    --grant-type="refresh_token"
+```
+
+创建客户端凭证授权的客户端：
+
+```bash
+php bin/hyperf.php oauth2:create-client \
+    --name="我的API服务" \
+    --grant-type="client_credentials"
+```
+
+## API 端点
+
+### 授权端点
+
+`GET /oauth/authorize`
+
+用于授权码授权流程。参数：
+- `response_type`: 必须是 `code`
+- `client_id`: 客户端 ID
+- `redirect_uri`: 必须与注册的回调 URI 匹配
+- `scope`: 空格分隔的作用域列表
+- `state`: CSRF 保护令牌
+- `code_challenge`: PKCE 代码挑战
+- `code_challenge_method`: PKCE 方法（通常是 `S256`）
+
+### 令牌端点
+
+`POST /oauth/token`
+
+用于交换授权码获取访问令牌或使用其他授权类型。
+
+### 受保护资源
+
+使用 `ResourceServerMiddleware` 保护路由：
+
+```php
+use FriendsOfHyperf\Oauth2\Server\Middleware\ResourceServerMiddleware;
+
+Router::addGroup('/api', function () {
+    Router::get('user', [UserController::class, 'index']);
+    Router::post('posts', [PostController::class, 'store']);
+})->add(ResourceServerMiddleware::class);
+```
+
+## 授权类型
+
+### 1. 客户端凭证授权
+
+用于服务器到服务器认证：
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "client_credentials",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "scope": "read write"
+    }'
+```
+
+### 2. 密码授权
+
+用于可信应用（移动应用、SPA）：
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "password",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "username": "user@example.com",
+        "password": "password",
+        "scope": "read write"
+    }'
+```
+
+### 3. 授权码授权
+
+用于需要用户交互的网页应用：
+
+**步骤1：重定向用户到授权端点**
+
+```
+https://your-server/oauth/authorize?response_type=code&client_id=your-client-id&redirect_uri=https://myapp.com/callback&scope=read&state=random-state&code_challenge=challenge&code_challenge_method=S256
+```
+
+**步骤2：交换授权码获取令牌**
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "authorization_code",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "redirect_uri": "https://myapp.com/callback",
+        "code_verifier": "verifier",
+        "code": "authorization-code-from-redirect"
+    }'
+```
+
+### 4. 刷新令牌授权
+
+获取新的访问令牌：
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "refresh_token",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "refresh_token": "your-refresh-token",
+        "scope": "read write"
+    }'
+```
+
+## 发起认证请求
+
+在 Authorization 头中包含访问令牌：
+
+```bash
+curl -X GET http://your-server/api/user \
+    -H "Authorization: Bearer your-access-token"
+```
+
+## 事件系统
+
+组件会分发以下事件，您可以监听：
+
+- `AuthorizationRequestResolveEvent`: 当授权请求需要用户批准时
+- `UserResolveEvent`: 当为密码授权解析用户时
+- `ScopeResolveEvent`: 当解析作用域时
+- `TokenRequestResolveEvent`: 当处理令牌请求时
+
+### 事件监听器示例
+
+```php
+<?php
+
+namespace App\Listener;
+
+use FriendsOfHyperf\Oauth2\Server\Event\UserResolveEvent;
+use Hyperf\Event\Annotation\Listener;
+
+#[Listener]
+class UserResolveListener
+{
+    public function listen(): array
+    {
+        return [
+            UserResolveEvent::class,
+        ];
+    }
+
+    public function process(object $event): void
+    {
+        // 验证用户凭据并返回用户ID
+        if ($event->getUsername() === 'admin' && $event->getPassword() === 'secret') {
+            $event->setUserId('1');
+        }
+    }
+}
+```
+
+## 数据库表
+
+该包创建以下表：
+
+- `oauth_clients`: OAuth2 客户端
+- `oauth_access_tokens`: 访问令牌
+- `oauth_refresh_tokens`: 刷新令牌
+- `oauth_auth_codes`: 授权码
+- `oauth_personal_access_clients`: 个人访问客户端
+
+## 自定义
+
+### 自定义用户提供程序
+
+通过监听 `UserResolveEvent` 实现您自己的用户解析逻辑。
+
+### 自定义作用域管理
+
+监听 `ScopeResolveEvent` 以实现自定义作用域逻辑。
+
+### 自定义令牌存储
+
+扩展存储库类以实现自定义存储后端。
+
+## 安全最佳实践
+
+1. 在生产环境中始终使用 HTTPS
+2. 使用适当的文件权限安全存储私钥
+3. 使用强加密密钥
+4. 为授权流程实施适当的 CSRF 保护
+5. 严格验证回调 URI
+6. 使用短生命周期的访问令牌和刷新令牌
+7. 在令牌端点上实施速率限制
+8. 记录和监控令牌使用情况
+
+## 测试
+
+在开发过程中，您可以使用内置命令测试 OAuth2 流程：
+
+```bash
+# 创建测试客户端
+php bin/hyperf.php oauth2:create-client \
+    --name="测试客户端" \
+    --redirect-uri="http://localhost:3000/callback" \
+    --grant-type="authorization_code" \
+    --grant-type="password" \
+    --grant-type="refresh_token"
+
+# 列出所有客户端
+php bin/hyperf.php oauth2:list-clients
+
+# 清除过期令牌
+php bin/hyperf.php oauth2:clear-expired-tokens
+```
+
+## 错误处理
+
+常见错误响应：
+
+- `invalid_client`: 客户端认证失败
+- `invalid_grant`: 无效的授权许可
+- `invalid_request`: 缺少必需参数
+- `invalid_scope`: 请求的作用域无效
+- `unsupported_grant_type`: 不支持的授权类型
+- `server_error`: 内部服务器错误
+
+## 许可证
+
+MIT
\ No newline at end of file
---FILE---
@@ -0,0 +1,366 @@
+# OAuth2 伺服器
+
+基於 [league/oauth2-server](https://oauth2.thephpleague.com/) 的 Hyperf 框架完整 OAuth2 伺服器實現。
+
+## 功能特性
+
+- 完整的 OAuth2 伺服器實現，支援：
+  - 客戶端憑證授權 (Client Credentials Grant)
+  - 密碼授權 (Password Grant)
+  - 刷新令牌授權 (Refresh Token Grant)
+  - 授權碼授權 (Authorization Code Grant，支援 PKCE)
+- 內置客戶端管理命令
+- 多種存儲後端 (Eloquent ORM)
+- 可自定義的令牌生命週期
+- 作用域管理
+- 事件驅動架構
+
+## 安裝
+
+### 1. 通過 Composer 安裝
+
+```bash
+composer require friendsofhyperf/oauth2-server
+```
+
+### 2. 發布配置
+
+```bash
+php bin/hyperf.php vendor:publish friendsofhyperf/oauth2-server
+```
+
+### 3. 生成加密密鑰
+
+```bash
+# 生成私鑰/公鑰對
+php bin/hyperf.php oauth2:generate-keypair
+```
+
+這將生成：
+- `storage/oauth2/private.key` - 用於簽名令牌的私鑰
+- `storage/oauth2/public.key` - 用於驗證令牌的公鑰
+
+### 4. 運行數據庫遷移
+
+```bash
+php bin/hyperf.php migrate
+```
+
+## 配置
+
+在 `config/autoload/oauth2-server.php` 中配置 OAuth2 伺服器：
+
+```php
+<?php
+
+return [
+    'authorization_server' => [
+        'private_key' => env('OAUTH2_PRIVATE_KEY', 'storage/oauth2/private.key'),
+        'private_key_passphrase' => env('OAUTH2_PRIVATE_KEY_PASSPHRASE'),
+        'encryption_key' => env('OAUTH2_ENCRYPTION_KEY'),
+        'encryption_key_type' => EncryptionKeyType::from(env('OAUTH2_ENCRYPTION_KEY_TYPE', 'plain')),
+        'response_type' => BearerTokenResponse::class,
+        'revoke_refresh_tokens' => true,
+        'access_token_ttl' => new DateInterval('PT1H'),
+        'auth_code_ttl' => new DateInterval('PT10M'),
+        'refresh_token_ttl' => new DateInterval('P1M'),
+        'enable_client_credentials_grant' => true,
+        'enable_password_grant' => true,
+        'enable_refresh_token_grant' => true,
+        'enable_auth_code_grant' => true,
+        'enable_implicit_grant' => false,
+        'require_code_challenge_for_public_clients' => true,
+        'persist_access_tokens' => true,
+    ],
+    'resource_server' => [
+        'public_key' => env('OAUTH2_PUBLIC_KEY', 'storage/oauth2/public.key'),
+        'jwt_leeway' => null,
+    ],
+    'scopes' => [
+        'available' => ['read', 'write', 'admin'],
+        'default' => ['read'],
+    ],
+];
+```
+
+## 環境變量
+
+在 `.env` 文件中設置以下環境變量：
+
+```bash
+# OAuth2 密鑰
+OAUTH2_PRIVATE_KEY=storage/oauth2/private.key
+OAUTH2_PUBLIC_KEY=storage/oauth2/public.key
+OAUTH2_PRIVATE_KEY_PASSPHRASE=
+OAUTH2_ENCRYPTION_KEY=your-encryption-key-here
+
+# 可選
+OAUTH2_ENCRYPTION_KEY_TYPE=plain
+```
+
+## 可用命令
+
+| 命令 | 描述 |
+|---------|-------------|
+| `oauth2:clear-expired-tokens` | 清除過期的訪問/刷新令牌 |
+| `oauth2:create-client` | 創建新的 OAuth2 客戶端 |
+| `oauth2:delete-client` | 刪除 OAuth2 客戶端 |
+| `oauth2:generate-keypair` | 生成私鑰/公鑰對 |
+| `oauth2:list-clients` | 列出所有 OAuth2 客戶端 |
+| `oauth2:update-client` | 更新 OAuth2 客戶端 |
+
+### 創建客戶端
+
+創建授權碼授權的客戶端：
+
+```bash
+php bin/hyperf.php oauth2:create-client \
+    --name="我的網頁應用" \
+    --redirect-uri="https://myapp.com/callback" \
+    --grant-type="authorization_code" \
+    --grant-type="refresh_token"
+```
+
+創建密碼授權的客戶端：
+
+```bash
+php bin/hyperf.php oauth2:create-client \
+    --name="我的移動應用" \
+    --grant-type="password" \
+    --grant-type="refresh_token"
+```
+
+創建客戶端憑證授權的客戶端：
+
+```bash
+php bin/hyperf.php oauth2:create-client \
+    --name="我的API服務" \
+    --grant-type="client_credentials"
+```
+
+## API 端點
+
+### 授權端點
+
+`GET /oauth/authorize`
+
+用於授權碼授權流程。參數：
+- `response_type`: 必須是 `code`
+- `client_id`: 客戶端 ID
+- `redirect_uri`: 必須與註冊的回調 URI 匹配
+- `scope`: 空格分隔的作用域列表
+- `state`: CSRF 保護令牌
+- `code_challenge`: PKCE 代碼挑戰
+- `code_challenge_method`: PKCE 方法（通常是 `S256`）
+
+### 令牌端點
+
+`POST /oauth/token`
+
+用於交換授權碼獲取訪問令牌或使用其他授權類型。
+
+### 受保護資源
+
+使用 `ResourceServerMiddleware` 保護路由：
+
+```php
+use FriendsOfHyperf\Oauth2\Server\Middleware\ResourceServerMiddleware;
+
+Router::addGroup('/api', function () {
+    Router::get('user', [UserController::class, 'index']);
+    Router::post('posts', [PostController::class, 'store']);
+})->add(ResourceServerMiddleware::class);
+```
+
+## 授權類型
+
+### 1. 客戶端憑證授權
+
+用於伺服器到伺服器認證：
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "client_credentials",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "scope": "read write"
+    }'
+```
+
+### 2. 密碼授權
+
+用於可信應用（移動應用、SPA）：
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "password",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "username": "user@example.com",
+        "password": "password",
+        "scope": "read write"
+    }'
+```
+
+### 3. 授權碼授權
+
+用於需要用戶交互的網頁應用：
+
+**步驟1：重定向用戶到授權端點**
+
+```
+https://your-server/oauth/authorize?response_type=code&client_id=your-client-id&redirect_uri=https://myapp.com/callback&scope=read&state=random-state&code_challenge=challenge&code_challenge_method=S256
+```
+
+**步驟2：交換授權碼獲取令牌**
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "authorization_code",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "redirect_uri": "https://myapp.com/callback",
+        "code_verifier": "verifier",
+        "code": "authorization-code-from-redirect"
+    }'
+```
+
+### 4. 刷新令牌授權
+
+獲取新的訪問令牌：
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "refresh_token",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "refresh_token": "your-refresh-token",
+        "scope": "read write"
+    }'
+```
+
+## 發起認證請求
+
+在 Authorization 頭中包含訪問令牌：
+
+```bash
+curl -X GET http://your-server/api/user \
+    -H "Authorization: Bearer your-access-token"
+```
+
+## 事件系統
+
+組件會分發以下事件，您可以監聽：
+
+- `AuthorizationRequestResolveEvent`: 當授權請求需要用戶批准時
+- `UserResolveEvent`: 當為密碼授權解析用戶時
+- `ScopeResolveEvent`: 當解析作用域時
+- `TokenRequestResolveEvent`: 當處理令牌請求時
+
+### 事件監聽器示例
+
+```php
+<?php
+
+namespace App\Listener;
+
+use FriendsOfHyperf\Oauth2\Server\Event\UserResolveEvent;
+use Hyperf\Event\Annotation\Listener;
+
+#[Listener]
+class UserResolveListener
+{
+    public function listen(): array
+    {
+        return [
+            UserResolveEvent::class,
+        ];
+    }
+
+    public function process(object $event): void
+    {
+        // 驗證用戶憑據並返回用戶ID
+        if ($event->getUsername() === 'admin' && $event->getPassword() === 'secret') {
+            $event->setUserId('1');
+        }
+    }
+}
+```
+
+## 數據庫表
+
+該包創建以下表：
+
+- `oauth_clients`: OAuth2 客戶端
+- `oauth_access_tokens`: 訪問令牌
+- `oauth_refresh_tokens`: 刷新令牌
+- `oauth_auth_codes`: 授權碼
+- `oauth_personal_access_clients`: 個人訪問客戶端
+
+## 自定義
+
+### 自定義用戶提供程序
+
+通過監聽 `UserResolveEvent` 實現您自己的用戶解析邏輯。
+
+### 自定義作用域管理
+
+監聽 `ScopeResolveEvent` 以實現自定義作用域邏輯。
+
+### 自定義令牌存儲
+
+擴展存儲庫類以實現自定義存儲後端。
+
+## 安全最佳實踐
+
+1. 在生產環境中始終使用 HTTPS
+2. 使用適當的文件權限安全存儲私鑰
+3. 使用強加密密鑰
+4. 為授權流程實施適當的 CSRF 保護
+5. 嚴格驗證回調 URI
+6. 使用短生命週期的訪問令牌和刷新令牌
+7. 在令牌端點上實施速率限制
+8. 記錄和監控令牌使用情況
+
+## 測試
+
+在開發過程中，您可以使用內置命令測試 OAuth2 流程：
+
+```bash
+# 創建測試客戶端
+php bin/hyperf.php oauth2:create-client \
+    --name="測試客戶端" \
+    --redirect-uri="http://localhost:3000/callback" \
+    --grant-type="authorization_code" \
+    --grant-type="password" \
+    --grant-type="refresh_token"
+
+# 列出所有客戶端
+php bin/hyperf.php oauth2:list-clients
+
+# 清除過期令牌
+php bin/hyperf.php oauth2:clear-expired-tokens
+```
+
+## 錯誤處理
+
+常見錯誤響應：
+
+- `invalid_client`: 客戶端認證失敗
+- `invalid_grant`: 無效的授權許可
+- `invalid_request`: 缺少必需參數
+- `invalid_scope`: 請求的作用域無效
+- `unsupported_grant_type`: 不支持的授權類型
+- `server_error`: 內部伺服器錯誤
+
+## 許可證
+
+MIT
\ No newline at end of file
---FILE---
@@ -0,0 +1,366 @@
+# OAuth2 伺服器
+
+基於 [league/oauth2-server](https://oauth2.thephpleague.com/) 的 Hyperf 框架完整 OAuth2 伺服器實現。
+
+## 功能特性
+
+- 完整的 OAuth2 伺服器實現，支援：
+  - 客戶端憑證授權 (Client Credentials Grant)
+  - 密碼授權 (Password Grant)
+  - 刷新令牌授權 (Refresh Token Grant)
+  - 授權碼授權 (Authorization Code Grant，支援 PKCE)
+- 內置客戶端管理命令
+- 多種存儲後端 (Eloquent ORM)
+- 可自定義的令牌生命週期
+- 作用域管理
+- 事件驅動架構
+
+## 安裝
+
+### 1. 通過 Composer 安裝
+
+```bash
+composer require friendsofhyperf/oauth2-server
+```
+
+### 2. 發布配置
+
+```bash
+php bin/hyperf.php vendor:publish friendsofhyperf/oauth2-server
+```
+
+### 3. 生成加密密鑰
+
+```bash
+# 生成私鑰/公鑰對
+php bin/hyperf.php oauth2:generate-keypair
+```
+
+這將生成：
+- `storage/oauth2/private.key` - 用於簽名令牌的私鑰
+- `storage/oauth2/public.key` - 用於驗證令牌的公鑰
+
+### 4. 運行數據庫遷移
+
+```bash
+php bin/hyperf.php migrate
+```
+
+## 配置
+
+在 `config/autoload/oauth2-server.php` 中配置 OAuth2 伺服器：
+
+```php
+<?php
+
+return [
+    'authorization_server' => [
+        'private_key' => env('OAUTH2_PRIVATE_KEY', 'storage/oauth2/private.key'),
+        'private_key_passphrase' => env('OAUTH2_PRIVATE_KEY_PASSPHRASE'),
+        'encryption_key' => env('OAUTH2_ENCRYPTION_KEY'),
+        'encryption_key_type' => EncryptionKeyType::from(env('OAUTH2_ENCRYPTION_KEY_TYPE', 'plain')),
+        'response_type' => BearerTokenResponse::class,
+        'revoke_refresh_tokens' => true,
+        'access_token_ttl' => new DateInterval('PT1H'),
+        'auth_code_ttl' => new DateInterval('PT10M'),
+        'refresh_token_ttl' => new DateInterval('P1M'),
+        'enable_client_credentials_grant' => true,
+        'enable_password_grant' => true,
+        'enable_refresh_token_grant' => true,
+        'enable_auth_code_grant' => true,
+        'enable_implicit_grant' => false,
+        'require_code_challenge_for_public_clients' => true,
+        'persist_access_tokens' => true,
+    ],
+    'resource_server' => [
+        'public_key' => env('OAUTH2_PUBLIC_KEY', 'storage/oauth2/public.key'),
+        'jwt_leeway' => null,
+    ],
+    'scopes' => [
+        'available' => ['read', 'write', 'admin'],
+        'default' => ['read'],
+    ],
+];
+```
+
+## 環境變量
+
+在 `.env` 文件中設置以下環境變量：
+
+```bash
+# OAuth2 密鑰
+OAUTH2_PRIVATE_KEY=storage/oauth2/private.key
+OAUTH2_PUBLIC_KEY=storage/oauth2/public.key
+OAUTH2_PRIVATE_KEY_PASSPHRASE=
+OAUTH2_ENCRYPTION_KEY=your-encryption-key-here
+
+# 可選
+OAUTH2_ENCRYPTION_KEY_TYPE=plain
+```
+
+## 可用命令
+
+| 命令 | 描述 |
+|---------|-------------|
+| `oauth2:clear-expired-tokens` | 清除過期的訪問/刷新令牌 |
+| `oauth2:create-client` | 創建新的 OAuth2 客戶端 |
+| `oauth2:delete-client` | 刪除 OAuth2 客戶端 |
+| `oauth2:generate-keypair` | 生成私鑰/公鑰對 |
+| `oauth2:list-clients` | 列出所有 OAuth2 客戶端 |
+| `oauth2:update-client` | 更新 OAuth2 客戶端 |
+
+### 創建客戶端
+
+創建授權碼授權的客戶端：
+
+```bash
+php bin/hyperf.php oauth2:create-client \
+    --name="我的網頁應用" \
+    --redirect-uri="https://myapp.com/callback" \
+    --grant-type="authorization_code" \
+    --grant-type="refresh_token"
+```
+
+創建密碼授權的客戶端：
+
+```bash
+php bin/hyperf.php oauth2:create-client \
+    --name="我的移動應用" \
+    --grant-type="password" \
+    --grant-type="refresh_token"
+```
+
+創建客戶端憑證授權的客戶端：
+
+```bash
+php bin/hyperf.php oauth2:create-client \
+    --name="我的API服務" \
+    --grant-type="client_credentials"
+```
+
+## API 端點
+
+### 授權端點
+
+`GET /oauth/authorize`
+
+用於授權碼授權流程。參數：
+- `response_type`: 必須是 `code`
+- `client_id`: 客戶端 ID
+- `redirect_uri`: 必須與註冊的回調 URI 匹配
+- `scope`: 空格分隔的作用域列表
+- `state`: CSRF 保護令牌
+- `code_challenge`: PKCE 代碼挑戰
+- `code_challenge_method`: PKCE 方法（通常是 `S256`）
+
+### 令牌端點
+
+`POST /oauth/token`
+
+用於交換授權碼獲取訪問令牌或使用其他授權類型。
+
+### 受保護資源
+
+使用 `ResourceServerMiddleware` 保護路由：
+
+```php
+use FriendsOfHyperf\Oauth2\Server\Middleware\ResourceServerMiddleware;
+
+Router::addGroup('/api', function () {
+    Router::get('user', [UserController::class, 'index']);
+    Router::post('posts', [PostController::class, 'store']);
+})->add(ResourceServerMiddleware::class);
+```
+
+## 授權類型
+
+### 1. 客戶端憑證授權
+
+用於伺服器到伺服器認證：
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "client_credentials",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "scope": "read write"
+    }'
+```
+
+### 2. 密碼授權
+
+用於可信應用（移動應用、SPA）：
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "password",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "username": "user@example.com",
+        "password": "password",
+        "scope": "read write"
+    }'
+```
+
+### 3. 授權碼授權
+
+用於需要用戶交互的網頁應用：
+
+**步驟1：重定向用戶到授權端點**
+
+```
+https://your-server/oauth/authorize?response_type=code&client_id=your-client-id&redirect_uri=https://myapp.com/callback&scope=read&state=random-state&code_challenge=challenge&code_challenge_method=S256
+```
+
+**步驟2：交換授權碼獲取令牌**
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "authorization_code",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "redirect_uri": "https://myapp.com/callback",
+        "code_verifier": "verifier",
+        "code": "authorization-code-from-redirect"
+    }'
+```
+
+### 4. 刷新令牌授權
+
+獲取新的訪問令牌：
+
+```bash
+curl -X POST http://your-server/oauth/token \
+    -H "Content-Type: application/json" \
+    -d '{
+        "grant_type": "refresh_token",
+        "client_id": "your-client-id",
+        "client_secret": "your-client-secret",
+        "refresh_token": "your-refresh-token",
+        "scope": "read write"
+    }'
+```
+
+## 發起認證請求
+
+在 Authorization 頭中包含訪問令牌：
+
+```bash
+curl -X GET http://your-server/api/user \
+    -H "Authorization: Bearer your-access-token"
+```
+
+## 事件系統
+
+組件會分發以下事件，您可以監聽：
+
+- `AuthorizationRequestResolveEvent`: 當授權請求需要用戶批准時
+- `UserResolveEvent`: 當為密碼授權解析用戶時
+- `ScopeResolveEvent`: 當解析作用域時
+- `TokenRequestResolveEvent`: 當處理令牌請求時
+
+### 事件監聽器示例
+
+```php
+<?php
+
+namespace App\Listener;
+
+use FriendsOfHyperf\Oauth2\Server\Event\UserResolveEvent;
+use Hyperf\Event\Annotation\Listener;
+
+#[Listener]
+class UserResolveListener
+{
+    public function listen(): array
+    {
+        return [
+            UserResolveEvent::class,
+        ];
+    }
+
+    public function process(object $event): void
+    {
+        // 驗證用戶憑據並返回用戶ID
+        if ($event->getUsername() === 'admin' && $event->getPassword() === 'secret') {
+            $event->setUserId('1');
+        }
+    }
+}
+```
+
+## 數據庫表
+
+該包創建以下表：
+
+- `oauth_clients`: OAuth2 客戶端
+- `oauth_access_tokens`: 訪問令牌
+- `oauth_refresh_tokens`: 刷新令牌
+- `oauth_auth_codes`: 授權碼
+- `oauth_personal_access_clients`: 個人訪問客戶端
+
+## 自定義
+
+### 自定義用戶提供程序
+
+通過監聽 `UserResolveEvent` 實現您自己的用戶解析邏輯。
+
+### 自定義作用域管理
+
+監聽 `ScopeResolveEvent` 以實現自定義作用域邏輯。
+
+### 自定義令牌存儲
+
+擴展存儲庫類以實現自定義存儲後端。
+
+## 安全最佳實踐
+
+1. 在生產環境中始終使用 HTTPS
+2. 使用適當的文件權限安全存儲私鑰
+3. 使用強加密密鑰
+4. 為授權流程實施適當的 CSRF 保護
+5. 嚴格驗證回調 URI
+6. 使用短生命週期的訪問令牌和刷新令牌
+7. 在令牌端點上實施速率限制
+8. 記錄和監控令牌使用情況
+
+## 測試
+
+在開發過程中，您可以使用內置命令測試 OAuth2 流程：
+
+```bash
+# 創建測試客戶端
+php bin/hyperf.php oauth2:create-client \
+    --name="測試客戶端" \
+    --redirect-uri="http://localhost:3000/callback" \
+    --grant-type="authorization_code" \
+    --grant-type="password" \
+    --grant-type="refresh_token"
+
+# 列出所有客戶端
+php bin/hyperf.php oauth2:list-clients
+
+# 清除過期令牌
+php bin/hyperf.php oauth2:clear-expired-tokens
+```
+
+## 錯誤處理
+
+常見錯誤響應：
+
+- `invalid_client`: 客戶端認證失敗
+- `invalid_grant`: 無效的授權許可
+- `invalid_request`: 缺少必需參數
+- `invalid_scope`: 請求的作用域無效
+- `unsupported_grant_type`: 不支持的授權類型
+- `server_error`: 內部伺服器錯誤
+
+## 許可證
+
+MIT
\ No newline at end of file
---FILE---
@@ -1,6 +1,6 @@
 # OAuth2 Server
 
-A complete OAuth2 server implementation for Hyperf framework, based on [league/oauth2-server](https://oauth2.thephpleague.com/).
+A complete OAuth2 server implementation for the Hyperf framework based on [league/oauth2-server](https://oauth2.thephpleague.com/).
 
 ## Features
 
@@ -9,7 +9,7 @@ A complete OAuth2 server implementation for Hyperf framework, based on [league/o
   - Password Grant
   - Refresh Token Grant
   - Authorization Code Grant (with PKCE support)
-- Built-in commands for client management
+- Built-in client management commands
 - Multiple storage backends (Eloquent ORM)
 - Customizable token lifetimes
 - Scope management
@@ -40,15 +40,15 @@ This will generate:
 - `storage/oauth2/private.key` - Private key for signing tokens
 - `storage/oauth2/public.key` - Public key for verifying tokens
 
-### 4. Run Migrations
+### 4. Run Database Migrations
 
 ```bash
 php bin/hyperf.php migrate
 ```
 
 ## Configuration
 
-Configure your OAuth2 server in `config/autoload/oauth2-server.php`:
+Configure the OAuth2 server in `config/autoload/oauth2-server.php`:
 
 ```php
 <?php
@@ -102,16 +102,16 @@ OAUTH2_ENCRYPTION_KEY_TYPE=plain
 
 | Command | Description |
 |---------|-------------|
-| `oauth2:clear-expired-tokens` | Remove expired access/refresh tokens |
-| `oauth2:create-client` | Create a new OAuth2 client |
-| `oauth2:delete-client` | Delete an OAuth2 client |
+| `oauth2:clear-expired-tokens` | Clear expired access/refresh tokens |
+| `oauth2:create-client` | Create new OAuth2 client |
+| `oauth2:delete-client` | Delete OAuth2 client |
 | `oauth2:generate-keypair` | Generate private/public key pair |
 | `oauth2:list-clients` | List all OAuth2 clients |
-| `oauth2:update-client` | Update an OAuth2 client |
+| `oauth2:update-client` | Update OAuth2 client |
 
-### Creating Clients
+### Create Client
 
-Create a client for Authorization Code Grant:
+Create client for authorization code grant:
 
 ```bash
 php bin/hyperf.php oauth2:create-client \
@@ -121,7 +121,7 @@ php bin/hyperf.php oauth2:create-client \
     --grant-type="refresh_token"
 ```
 
-Create a client for Password Grant:
+Create client for password grant:
 
 ```bash
 php bin/hyperf.php oauth2:create-client \
@@ -130,7 +130,7 @@ php bin/hyperf.php oauth2:create-client \
     --grant-type="refresh_token"
 ```
 
-Create a client for Client Credentials Grant:
+Create client for client credentials grant:
 
 ```bash
 php bin/hyperf.php oauth2:create-client \
@@ -144,11 +144,11 @@ php bin/hyperf.php oauth2:create-client \
 
 `GET /oauth/authorize`
 
-Used for Authorization Code Grant flow. Parameters:
+For authorization code flow. Parameters:
 - `response_type`: Must be `code`
-- `client_id`: Your client ID
-- `redirect_uri`: Must match registered redirect URI
-- `scope`: Space-separated list of scopes
+- `client_id`: Client ID
+- `redirect_uri`: Must match registered callback URI
+- `scope`: Space-separated scope list
 - `state`: CSRF protection token
 - `code_challenge`: PKCE code challenge
 - `code_challenge_method`: PKCE method (usually `S256`)
@@ -157,14 +157,14 @@ Used for Authorization Code Grant flow. Parameters:
 
 `POST /oauth/token`
 
-Used to exchange authorization code for access token or use other grant types.
+For exchanging authorization codes for access tokens or using other grant types.
 
 ### Protected Resources
 
-Use `ResourceServerMiddleware` to protect your routes:
+Protect routes with `ResourceServerMiddleware`:
 
 ```php
-use FriendsOfHyperf/oauth2/server/Middleware//ResourceServerMiddleware;
+use FriendsOfHyperf\Oauth2\Server\Middleware\ResourceServerMiddleware;
 
 Router::addGroup('/api', function () {
     Router::get('user', [UserController::class, 'index']);
@@ -208,15 +208,15 @@ curl -X POST http://your-server/oauth/token \
 
 ### 3. Authorization Code Grant
 
-For web applications with user interaction:
+For web applications requiring user interaction:
 
 **Step 1: Redirect user to authorization endpoint**
 
 ```
 https://your-server/oauth/authorize?response_type=code&client_id=your-client-id&redirect_uri=https://myapp.com/callback&scope=read&state=random-state&code_challenge=challenge&code_challenge_method=S256
 ```
 
-**Step 2: Exchange code for token**
+**Step 2: Exchange authorization code for token**
 
 ```bash
 curl -X POST http://your-server/oauth/token \
@@ -233,7 +233,7 @@ curl -X POST http://your-server/oauth/token \
 
 ### 4. Refresh Token Grant
 
-To get new access tokens:
+Obtain new access token:
 
 ```bash
 curl -X POST http://your-server/oauth/token \
@@ -249,16 +249,16 @@ curl -X POST http://your-server/oauth/token \
 
 ## Making Authenticated Requests
 
-Include the access token in the Authorization header:
+Include access token in Authorization header:
 
 ```bash
 curl -X GET http://your-server/api/user \
     -H "Authorization: Bearer your-access-token"
 ```
 
-## Events
+## Event System
 
-The component dispatches several events you can listen to:
+The component dispatches these events you can listen for:
 
 - `AuthorizationRequestResolveEvent`: When authorization request needs user approval
 - `UserResolveEvent`: When resolving user for password grant
@@ -297,7 +297,7 @@ class UserResolveListener
 
 ## Database Tables
 
-The package creates the following tables:
+The package creates these tables:
 
 - `oauth_clients`: OAuth2 clients
 - `oauth_access_tokens`: Access tokens
@@ -317,25 +317,25 @@ Listen to `ScopeResolveEvent` to implement custom scope logic.
 
 ### Custom Token Storage
 
-Extend the repository classes to implement custom storage backends.
+Extend repository classes to implement custom storage backends.
 
 ## Security Best Practices
 
 1. Always use HTTPS in production
 2. Store private keys securely with proper file permissions
 3. Use strong encryption keys
-4. Implement proper CSRF protection for authorization flows
-5. Validate redirect URIs strictly
-6. Use short-lived access tokens and refresh tokens
-7. Implement rate limiting on token endpoints
+4. Implement proper CSRF protection for authorization flow
+5. Strictly validate callback URIs
+6. Use short-lived access tokens with refresh tokens
+7. Implement rate limiting on token endpoint
 8. Log and monitor token usage
 
 ## Testing
 
-During development, you can test the OAuth2 flow with the built-in commands:
+During development, you can test OAuth2 flows using built-in commands:
 
 ```bash
-# Create a test client
+# Create test client
 php bin/hyperf.php oauth2:create-client \
     --name="Test Client" \
     --redirect-uri="http://localhost:3000/callback" \
@@ -355,10 +355,10 @@ php bin/hyperf.php oauth2:clear-expired-tokens
 Common error responses:
 
 - `invalid_client`: Client authentication failed
-- `invalid_grant`: Invalid authorization grant
+- `invalid_grant`: Invalid grant
 - `invalid_request`: Missing required parameters
 - `invalid_scope`: Requested scope is invalid
-- `unsupported_grant_type`: Grant type not supported
+- `unsupported_grant_type`: Unsupported grant type
 - `server_error`: Internal server error
 
 ## License
---FILE---
@@ -1,15 +1,15 @@
-# OAuth2 伺服器
+# OAuth2 服務器
 
-基於 [league/oauth2-server](https://oauth2.thephpleague.com/) 的 Hyperf 框架完整 OAuth2 伺服器實現。
+基於 [league/oauth2-server](https://oauth2.thephpleague.com/) 的 Hyperf 框架完整 OAuth2 服務器實現。
 
 ## 功能特性
 
-- 完整的 OAuth2 伺服器實現，支援：
-  - 客戶端憑證授權 (Client Credentials Grant)
+- 完整的 OAuth2 服務器實現，支持：
+  - 客户端憑證授權 (Client Credentials Grant)
   - 密碼授權 (Password Grant)
   - 刷新令牌授權 (Refresh Token Grant)
-  - 授權碼授權 (Authorization Code Grant，支援 PKCE)
-- 內置客戶端管理命令
+  - 授權碼授權 (Authorization Code Grant，支持 PKCE)
+- 內置客户端管理命令
 - 多種存儲後端 (Eloquent ORM)
 - 可自定義的令牌生命週期
 - 作用域管理
@@ -23,7 +23,7 @@
 composer require friendsofhyperf/oauth2-server
 ```
 
-### 2. 發布配置
+### 2. 發佈配置
 
 ```bash
 php bin/hyperf.php vendor:publish friendsofhyperf/oauth2-server
@@ -48,7 +48,7 @@ php bin/hyperf.php migrate
 
 ## 配置
 
-在 `config/autoload/oauth2-server.php` 中配置 OAuth2 伺服器：
+在 `config/autoload/oauth2-server.php` 中配置 OAuth2 服務器：
 
 ```php
 <?php
@@ -103,15 +103,15 @@ OAUTH2_ENCRYPTION_KEY_TYPE=plain
 | 命令 | 描述 |
 |---------|-------------|
 | `oauth2:clear-expired-tokens` | 清除過期的訪問/刷新令牌 |
-| `oauth2:create-client` | 創建新的 OAuth2 客戶端 |
-| `oauth2:delete-client` | 刪除 OAuth2 客戶端 |
+| `oauth2:create-client` | 創建新的 OAuth2 客户端 |
+| `oauth2:delete-client` | 刪除 OAuth2 客户端 |
 | `oauth2:generate-keypair` | 生成私鑰/公鑰對 |
-| `oauth2:list-clients` | 列出所有 OAuth2 客戶端 |
-| `oauth2:update-client` | 更新 OAuth2 客戶端 |
+| `oauth2:list-clients` | 列出所有 OAuth2 客户端 |
+| `oauth2:update-client` | 更新 OAuth2 客户端 |
 
-### 創建客戶端
+### 創建客户端
 
-創建授權碼授權的客戶端：
+創建授權碼授權的客户端：
 
 ```bash
 php bin/hyperf.php oauth2:create-client \
@@ -121,7 +121,7 @@ php bin/hyperf.php oauth2:create-client \
     --grant-type="refresh_token"
 ```
 
-創建密碼授權的客戶端：
+創建密碼授權的客户端：
 
 ```bash
 php bin/hyperf.php oauth2:create-client \
@@ -130,7 +130,7 @@ php bin/hyperf.php oauth2:create-client \
     --grant-type="refresh_token"
 ```
 
-創建客戶端憑證授權的客戶端：
+創建客户端憑證授權的客户端：
 
 ```bash
 php bin/hyperf.php oauth2:create-client \
@@ -146,7 +146,7 @@ php bin/hyperf.php oauth2:create-client \
 
 用於授權碼授權流程。參數：
 - `response_type`: 必須是 `code`
-- `client_id`: 客戶端 ID
+- `client_id`: 客户端 ID
 - `redirect_uri`: 必須與註冊的回調 URI 匹配
 - `scope`: 空格分隔的作用域列表
 - `state`: CSRF 保護令牌
@@ -174,9 +174,9 @@ Router::addGroup('/api', function () {
 
 ## 授權類型
 
-### 1. 客戶端憑證授權
+### 1. 客户端憑證授權
 
-用於伺服器到伺服器認證：
+用於服務器到服務器認證：
 
 ```bash
 curl -X POST http://your-server/oauth/token \
@@ -208,9 +208,9 @@ curl -X POST http://your-server/oauth/token \
 
 ### 3. 授權碼授權
 
-用於需要用戶交互的網頁應用：
+用於需要用户交互的網頁應用：
 
-**步驟1：重定向用戶到授權端點**
+**步驟1：重定向用户到授權端點**
 
 ```
 https://your-server/oauth/authorize?response_type=code&client_id=your-client-id&redirect_uri=https://myapp.com/callback&scope=read&state=random-state&code_challenge=challenge&code_challenge_method=S256
@@ -260,8 +260,8 @@ curl -X GET http://your-server/api/user \
 
 組件會分發以下事件，您可以監聽：
 
-- `AuthorizationRequestResolveEvent`: 當授權請求需要用戶批准時
-- `UserResolveEvent`: 當為密碼授權解析用戶時
+- `AuthorizationRequestResolveEvent`: 當授權請求需要用户批准時
+- `UserResolveEvent`: 當為密碼授權解析用户時
 - `ScopeResolveEvent`: 當解析作用域時
 - `TokenRequestResolveEvent`: 當處理令牌請求時
 
@@ -287,7 +287,7 @@ class UserResolveListener
 
     public function process(object $event): void
     {
-        // 驗證用戶憑據並返回用戶ID
+        // 驗證用户憑據並返回用户ID
         if ($event->getUsername() === 'admin' && $event->getPassword() === 'secret') {
             $event->setUserId('1');
         }
@@ -299,17 +299,17 @@ class UserResolveListener
 
 該包創建以下表：
 
-- `oauth_clients`: OAuth2 客戶端
+- `oauth_clients`: OAuth2 客户端
 - `oauth_access_tokens`: 訪問令牌
 - `oauth_refresh_tokens`: 刷新令牌
 - `oauth_auth_codes`: 授權碼
-- `oauth_personal_access_clients`: 個人訪問客戶端
+- `oauth_personal_access_clients`: 個人訪問客户端
 
 ## 自定義
 
-### 自定義用戶提供程序
+### 自定義用户提供程序
 
-通過監聽 `UserResolveEvent` 實現您自己的用戶解析邏輯。
+通過監聽 `UserResolveEvent` 實現您自己的用户解析邏輯。
 
 ### 自定義作用域管理
 
@@ -335,15 +335,15 @@ class UserResolveListener
 在開發過程中，您可以使用內置命令測試 OAuth2 流程：
 
 ```bash
-# 創建測試客戶端
+# 創建測試客户端
 php bin/hyperf.php oauth2:create-client \
-    --name="測試客戶端" \
+    --name="測試客户端" \
     --redirect-uri="http://localhost:3000/callback" \
     --grant-type="authorization_code" \
     --grant-type="password" \
     --grant-type="refresh_token"
 
-# 列出所有客戶端
+# 列出所有客户端
 php bin/hyperf.php oauth2:list-clients
 
 # 清除過期令牌
@@ -354,12 +354,12 @@ php bin/hyperf.php oauth2:clear-expired-tokens
 
 常見錯誤響應：
 
-- `invalid_client`: 客戶端認證失敗
+- `invalid_client`: 客户端認證失敗
 - `invalid_grant`: 無效的授權許可
 - `invalid_request`: 缺少必需參數
 - `invalid_scope`: 請求的作用域無效
 - `unsupported_grant_type`: 不支持的授權類型
-- `server_error`: 內部伺服器錯誤
+- `server_error`: 內部服務器錯誤
 
 ## 許可證
 
---FILE---
@@ -7,29 +7,29 @@
 - 完整的 OAuth2 伺服器實現，支援：
   - 客戶端憑證授權 (Client Credentials Grant)
   - 密碼授權 (Password Grant)
-  - 刷新令牌授權 (Refresh Token Grant)
+  - 重新整理令牌授權 (Refresh Token Grant)
   - 授權碼授權 (Authorization Code Grant，支援 PKCE)
-- 內置客戶端管理命令
-- 多種存儲後端 (Eloquent ORM)
+- 內建客戶端管理命令
+- 多種儲存後端 (Eloquent ORM)
 - 可自定義的令牌生命週期
 - 作用域管理
 - 事件驅動架構
 
 ## 安裝
 
-### 1. 通過 Composer 安裝
+### 1. 透過 Composer 安裝
 
 ```bash
 composer require friendsofhyperf/oauth2-server
 ```
 
-### 2. 發布配置
+### 2. 釋出配置
 
 ```bash
 php bin/hyperf.php vendor:publish friendsofhyperf/oauth2-server
 ```
 
-### 3. 生成加密密鑰
+### 3. 生成加密金鑰
 
 ```bash
 # 生成私鑰/公鑰對
@@ -40,7 +40,7 @@ php bin/hyperf.php oauth2:generate-keypair
 - `storage/oauth2/private.key` - 用於簽名令牌的私鑰
 - `storage/oauth2/public.key` - 用於驗證令牌的公鑰
 
-### 4. 運行數據庫遷移
+### 4. 執行資料庫遷移
 
 ```bash
 php bin/hyperf.php migrate
@@ -83,12 +83,12 @@ return [
 ];
 ```
 
-## 環境變量
+## 環境變數
 
-在 `.env` 文件中設置以下環境變量：
+在 `.env` 檔案中設定以下環境變數：
 
 ```bash
-# OAuth2 密鑰
+# OAuth2 金鑰
 OAUTH2_PRIVATE_KEY=storage/oauth2/private.key
 OAUTH2_PUBLIC_KEY=storage/oauth2/public.key
 OAUTH2_PRIVATE_KEY_PASSPHRASE=
@@ -102,16 +102,16 @@ OAUTH2_ENCRYPTION_KEY_TYPE=plain
 
 | 命令 | 描述 |
 |---------|-------------|
-| `oauth2:clear-expired-tokens` | 清除過期的訪問/刷新令牌 |
-| `oauth2:create-client` | 創建新的 OAuth2 客戶端 |
+| `oauth2:clear-expired-tokens` | 清除過期的訪問/重新整理令牌 |
+| `oauth2:create-client` | 建立新的 OAuth2 客戶端 |
 | `oauth2:delete-client` | 刪除 OAuth2 客戶端 |
 | `oauth2:generate-keypair` | 生成私鑰/公鑰對 |
 | `oauth2:list-clients` | 列出所有 OAuth2 客戶端 |
 | `oauth2:update-client` | 更新 OAuth2 客戶端 |
 
-### 創建客戶端
+### 建立客戶端
 
-創建授權碼授權的客戶端：
+建立授權碼授權的客戶端：
 
 ```bash
 php bin/hyperf.php oauth2:create-client \
@@ -121,7 +121,7 @@ php bin/hyperf.php oauth2:create-client \
     --grant-type="refresh_token"
 ```
 
-創建密碼授權的客戶端：
+建立密碼授權的客戶端：
 
 ```bash
 php bin/hyperf.php oauth2:create-client \
@@ -130,7 +130,7 @@ php bin/hyperf.php oauth2:create-client \
     --grant-type="refresh_token"
 ```
 
-創建客戶端憑證授權的客戶端：
+建立客戶端憑證授權的客戶端：
 
 ```bash
 php bin/hyperf.php oauth2:create-client \
@@ -144,20 +144,20 @@ php bin/hyperf.php oauth2:create-client \
 
 `GET /oauth/authorize`
 
-用於授權碼授權流程。參數：
+用於授權碼授權流程。引數：
 - `response_type`: 必須是 `code`
 - `client_id`: 客戶端 ID
-- `redirect_uri`: 必須與註冊的回調 URI 匹配
+- `redirect_uri`: 必須與註冊的回撥 URI 匹配
 - `scope`: 空格分隔的作用域列表
 - `state`: CSRF 保護令牌
-- `code_challenge`: PKCE 代碼挑戰
+- `code_challenge`: PKCE 程式碼挑戰
 - `code_challenge_method`: PKCE 方法（通常是 `S256`）
 
 ### 令牌端點
 
 `POST /oauth/token`
 
-用於交換授權碼獲取訪問令牌或使用其他授權類型。
+用於交換授權碼獲取訪問令牌或使用其他授權型別。
 
 ### 受保護資源
 
@@ -172,7 +172,7 @@ Router::addGroup('/api', function () {
 })->add(ResourceServerMiddleware::class);
 ```
 
-## 授權類型
+## 授權型別
 
 ### 1. 客戶端憑證授權
 
@@ -208,9 +208,9 @@ curl -X POST http://your-server/oauth/token \
 
 ### 3. 授權碼授權
 
-用於需要用戶交互的網頁應用：
+用於需要使用者互動的網頁應用：
 
-**步驟1：重定向用戶到授權端點**
+**步驟1：重定向使用者到授權端點**
 
 ```
 https://your-server/oauth/authorize?response_type=code&client_id=your-client-id&redirect_uri=https://myapp.com/callback&scope=read&state=random-state&code_challenge=challenge&code_challenge_method=S256
@@ -231,7 +231,7 @@ curl -X POST http://your-server/oauth/token \
     }'
 ```
 
-### 4. 刷新令牌授權
+### 4. 重新整理令牌授權
 
 獲取新的訪問令牌：
 
@@ -258,10 +258,10 @@ curl -X GET http://your-server/api/user \
 
 ## 事件系統
 
-組件會分發以下事件，您可以監聽：
+元件會分發以下事件，您可以監聽：
 
-- `AuthorizationRequestResolveEvent`: 當授權請求需要用戶批准時
-- `UserResolveEvent`: 當為密碼授權解析用戶時
+- `AuthorizationRequestResolveEvent`: 當授權請求需要使用者批准時
+- `UserResolveEvent`: 當為密碼授權解析使用者時
 - `ScopeResolveEvent`: 當解析作用域時
 - `TokenRequestResolveEvent`: 當處理令牌請求時
 
@@ -287,55 +287,55 @@ class UserResolveListener
 
     public function process(object $event): void
     {
-        // 驗證用戶憑據並返回用戶ID
+        // 驗證使用者憑據並返回使用者ID
         if ($event->getUsername() === 'admin' && $event->getPassword() === 'secret') {
             $event->setUserId('1');
         }
     }
 }
 ```
 
-## 數據庫表
+## 資料庫表
 
-該包創建以下表：
+該包建立以下表：
 
 - `oauth_clients`: OAuth2 客戶端
 - `oauth_access_tokens`: 訪問令牌
-- `oauth_refresh_tokens`: 刷新令牌
+- `oauth_refresh_tokens`: 重新整理令牌
 - `oauth_auth_codes`: 授權碼
 - `oauth_personal_access_clients`: 個人訪問客戶端
 
 ## 自定義
 
-### 自定義用戶提供程序
+### 自定義使用者提供程式
 
-通過監聽 `UserResolveEvent` 實現您自己的用戶解析邏輯。
+透過監聽 `UserResolveEvent` 實現您自己的使用者解析邏輯。
 
 ### 自定義作用域管理
 
 監聽 `ScopeResolveEvent` 以實現自定義作用域邏輯。
 
-### 自定義令牌存儲
+### 自定義令牌儲存
 
-擴展存儲庫類以實現自定義存儲後端。
+擴充套件儲存庫類以實現自定義儲存後端。
 
 ## 安全最佳實踐
 
 1. 在生產環境中始終使用 HTTPS
-2. 使用適當的文件權限安全存儲私鑰
-3. 使用強加密密鑰
+2. 使用適當的檔案許可權安全儲存私鑰
+3. 使用強加密金鑰
 4. 為授權流程實施適當的 CSRF 保護
-5. 嚴格驗證回調 URI
-6. 使用短生命週期的訪問令牌和刷新令牌
+5. 嚴格驗證回撥 URI
+6. 使用短生命週期的訪問令牌和重新整理令牌
 7. 在令牌端點上實施速率限制
 8. 記錄和監控令牌使用情況
 
 ## 測試
 
-在開發過程中，您可以使用內置命令測試 OAuth2 流程：
+在開發過程中，您可以使用內建命令測試 OAuth2 流程：
 
 ```bash
-# 創建測試客戶端
+# 建立測試客戶端
 php bin/hyperf.php oauth2:create-client \
     --name="測試客戶端" \
     --redirect-uri="http://localhost:3000/callback" \
@@ -356,9 +356,9 @@ php bin/hyperf.php oauth2:clear-expired-tokens
 
 - `invalid_client`: 客戶端認證失敗
 - `invalid_grant`: 無效的授權許可
-- `invalid_request`: 缺少必需參數
+- `invalid_request`: 缺少必需引數
 - `invalid_scope`: 請求的作用域無效
-- `unsupported_grant_type`: 不支持的授權類型
+- `unsupported_grant_type`: 不支援的授權型別
 - `server_error`: 內部伺服器錯誤
 
 ## 許可證
---FILE---
@@ -141,6 +141,10 @@ const sidebar:DefaultTheme.Sidebar = {
                     text: 'Notification Mail',
                     link: '/en/components/notification-mail.md'
                 },
+                {
+                    text: 'OAuth2 Server',
+                    link: '/en/components/oauth2-server.md'
+                },
                 {
                     text: 'OpenAI Client',
                     link: '/en/components/openai-client.md'
---FILE---
@@ -154,6 +154,10 @@ const sidebar:DefaultTheme.Sidebar = {
                     text: 'Notification Mail',
                     link: '/zh-cn/components/notification-mail.md'
                 },
+                {
+                    text: 'OAuth2 服务器',
+                    link: '/zh-cn/components/oauth2-server.md'
+                },
                 {
                     text: 'OpenAI Client',
                     link: '/zh-cn/components/openai-client.md'
---FILE---
@@ -154,6 +154,10 @@ const sidebar:DefaultTheme.Sidebar = {
                     text: 'Notification Mail',
                     link: '/zh-hk/components/notification-mail.md'
                 },
+                {
+                    text: 'OAuth2 服務器',
+                    link: '/zh-hk/components/oauth2-server.md'
+                },
                 {
                     text: 'OpenAI Client',
                     link: '/zh-hk/components/openai-client.md'
---FILE---
@@ -154,6 +154,10 @@ const sidebar:DefaultTheme.Sidebar = {
                     text: 'Notification Mail',
                     link: '/zh-tw/components/notification-mail.md'
                 },
+                {
+                    text: 'OAuth2 伺服器',
+                    link: '/zh-tw/components/oauth2-server.md'
+                },
                 {
                     text: 'OpenAI Client',
                     link: '/zh-tw/components/openai-client.md'
---FILE---
@@ -0,0 +1,12 @@
+{
+  "permissions": {
+    "allow": [
+      "Bash(git checkout:*)",
+      "Bash(git add:*)",
+      "Bash(git push:*)",
+      "Bash(gh pr create:*)",
+      "Bash(git commit:*)"
+    ],
+    "deny": []
+  }
+}
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately states comprehensive OAuth2 documentation was added in English, zh-CN, zh-HK, and zh-TW, and code patches confirm all four documentation files plus sidebar entries were created as described.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description matches the implementation exactly - documentation files in all four languages were added with complete content covering installation, configuration, grant types, API endpoints, and security practices as claimed.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description perfectly matches the code changes, with comprehensive documentation added in all claimed languages and sidebar navigation updated accordingly.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
