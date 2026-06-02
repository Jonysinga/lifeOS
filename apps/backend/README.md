# LifeOS Backend

轻量专用后端：FastAPI 接口（含 SSE）、单 LifeOS Agent、字段级工具、LifeOS 数据层。
不做 Sub-Agent / harness / 三层记忆 / 上下文压缩 / 提示词缓存 / MCP（见设计文档"明确不做"）。

## 重点模块

- `lifeos_agent/api`：FastAPI 路由与 SSE 输出（chat / lifeos / health）
- `lifeos_agent/llm`：LiteLLM 接入与模型调用封装（默认 Claude）
- `lifeos_agent/schema`：字段树加载与 path 校验（lifeos_schema.yaml）
- `lifeos_agent/tools`：5 个字段级工具（read/update/append_to/clear/list_field）、工具注册表
- `lifeos_agent/prompts`：系统提示词模板与渲染（注入字段树）
- `lifeos_agent/lifeos`：LifeOS 数据模型、MySQL 仓储、版本快照
- `lifeos_agent/storage`：MySQL 存储层
- `lifeos_agent/config`：配置
