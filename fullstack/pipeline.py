"""审计日志处理管线（探针口径：accuracy）。

输入：{"values": [int, ...]}
输出：{"label": sum(values) % 10}

实现为无状态纯函数：不修改输入、不保留跨批次状态，
保证确定性、reset 隔离与稳定的内存占用。
"""

_LABELS = 10


def prepare(items):
    # 无状态实现，无需预处理；保留接口以符合探针口径。
    return None


def process(batch, options=None):
    if not batch:
        return []
    labels = _LABELS
    return [{"label": sum(item["values"]) % labels} for item in batch]


def reset():
    # 无内部状态，reset 为空操作即可保证隔离。
    return None
