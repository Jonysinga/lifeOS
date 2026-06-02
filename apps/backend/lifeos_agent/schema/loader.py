"""加载并校验 LifeOS 字段树（configs/lifeos_schema.yaml）。

字段树是 Agent / 工具层 / 前端的单一数据源：
- 提供合法 path 集合，工具层据此校验写入目标
- 提供字段 type（single/list），决定 update 还是 append
- 提供字段树文本，注入 Agent prompt 与前端渲染
"""


class SchemaLoader:
    """加载 lifeos_schema.yaml，提供 path 校验与字段类型查询。"""

    def load(self, path: str) -> None:
        """读取并解析 yaml，构建 path -> field 索引。"""

    def is_valid_path(self, path: str) -> bool:
        """path 是否在字段树中（非法 path 拒绝写入）。"""

    def field_type(self, path: str) -> str:
        """返回字段类型：'single' | 'list'。"""

    def list_fields(self, section: str | None = None) -> list:
        """列出字段树（可按 section 过滤），用于 list_fields 工具与前端。"""
