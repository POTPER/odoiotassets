"""部署设置读写。

读写 ~/.config/publish-switcher/settings.json；保存时保留未知字段，避免丢工程师自定义项。
"""
from pathlib import Path

from publish_switcher.common.files import atomic_json, read_json
from publish_switcher.sync.formats import DEFAULT_EXTENSIONS, PREVIOUS_DEFAULT_EXTENSIONS, normalize_extensions


def read_settings(path):
    try:
        data = read_json(Path(path))
    except FileNotFoundError:
        return {}
    if not isinstance(data, dict):
        raise ValueError("设置文件格式无效。")
    # 旧版保存其他设置时也会写入当时的默认格式。只迁移这组值，不改自定义选择。
    if "file_extensions" in data and "file_extensions_version" not in data:
        try:
            if normalize_extensions(data["file_extensions"]) == PREVIOUS_DEFAULT_EXTENSIONS:
                data["file_extensions"] = list(DEFAULT_EXTENSIONS)
        except ValueError:
            pass  # 仍由各入口按原有规则处理无效设置。
    return data


def save_settings(path, changes):
    data = read_settings(path)
    data.update(changes)
    if "file_extensions" in changes:
        data["file_extensions_version"] = 2
    atomic_json(path, data)
    return data
