# LifeOS

LifeOS 是一个通过 AI 对话持续沉淀个人人生管理体系的应用。

当前优先级：先完成后端 Agent MVP，让「聊天 -> 写入 LifeOS -> 推送变更事件」闭环跑通。

## 目录概览

```text
lifeOS/
├── apps/
│   ├── backend/          # FastAPI + Agent 后端
│   └── frontend/         # 前端应用，当前先占位
├── configs/              # agent 配置、lifeos_schema.yaml（字段树）、模型配置
├── data/                 # 本地 LifeOS 数据等占位
├── scripts/              # 开发与运维脚本
├── tests/                # 测试
└── 需求和设计文档/        # 产品、架构、分工文档
```
