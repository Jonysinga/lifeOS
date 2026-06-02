"""LifeOS 字段级工具（5 个）。

核心机制：每次只操作一个由 path 指定的字段，物理上不碰其他字段，
从机制上保证"不破坏已有内容"——不做全量替换、不做复杂 merge 仲裁。

所有 path 必须在字段树（lifeos_schema.yaml）中合法，否则拒绝。
"""


class ReadFieldTool:
    """read_field(path)：读取指定字段当前内容。写前先读，避免重复。"""


class UpdateFieldTool:
    """update_field(path, content)：覆盖单值字段（single）。

    仅用于 single 类型，或用户明确要求替换。覆盖前存版本快照。
    """


class AppendToFieldTool:
    """append_to_field(path, item)：向列表字段（list）追加一条。

    只增不覆盖，原有条目不动。
    """


class ClearFieldTool:
    """clear_field(path)：清空指定字段。需用户明确确认。"""


class ListFieldsTool:
    """list_fields(section=None)：列出字段树 + 填写状态。

    用于 Agent 判断写哪个字段、onboarding 进度、前端渲染。
    """
