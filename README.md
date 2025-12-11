# ConfigManager

一个简单的配置管理工具库，提供配置文件读取、解析和管理功能。

## Features

- 配置加载（load_config）- 从 JSON 文件加载配置
- 配置保存（save_config）- 保存配置到 JSON 文件
- 配置合并（merge_configs）- 合并多个配置字典
- 配置验证（validate_config）- 验证必需的配置项
- 嵌套取值（get_nested_value）- 使用点号路径获取嵌套值
- 嵌套设值（set_nested_value）- 使用点号路径设置嵌套值

## Installation

```bash
git clone https://github.com/mcpmark-test-xjtu/ConfigManager.git
cd ConfigManager
pip install -e .
```

## Usage

### 加载配置

```python
from configmanager import load_config

config = load_config("config.json", default={"debug": False})
print(config)
```

### 合并配置

```python
from configmanager import merge_configs

base = {"database": {"host": "localhost"}}
override = {"database": {"port": 5432}}
config = merge_configs(base, override)
# {'database': {'host': 'localhost', 'port': 5432}}
```

### 获取嵌套值

```python
from configmanager import get_nested_value

config = {"database": {"host": "localhost", "port": 5432}}
host = get_nested_value(config, "database.host")
# 'localhost'
```

## Dependencies

- Python >= 3.7
- pyyaml >= 6.0 (可选，用于 YAML 支持)
- toml >= 0.10.0 (可选，用于 TOML 支持)

## Contributing

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

## License

MIT License - 详见 [LICENSE](LICENSE) 文件

