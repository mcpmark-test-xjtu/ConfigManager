"""
ConfigManager - 配置管理工具库

提供配置文件读取、解析和管理功能
"""

__version__ = "0.2.0"

from .core import (
    load_config,
    save_config,
    merge_configs,
    validate_config,
    get_nested_value,
    set_nested_value
)

__all__ = [
    "load_config",
    "save_config",
    "merge_configs",
    "validate_config",
    "get_nested_value",
    "set_nested_value"
]

