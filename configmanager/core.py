"""
Core configuration management functions
"""

import json
import os
from typing import Any, Dict, List, Optional


def load_config(filepath: str, default: Optional[Dict] = None) -> Dict:
    """
    Load configuration from a JSON file.
    
    Args:
        filepath: Path to the config file
        default: Default config if file doesn't exist
        
    Returns:
        Configuration dictionary
        
    Example:
        >>> config = load_config("config.json")
        >>> print(config.get("debug", False))
    """
    if not os.path.exists(filepath):
        return default or {}
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return default or {}


def save_config(config: Dict, filepath: str, indent: int = 2) -> bool:
    """
    Save configuration to a JSON file.
    
    Args:
        config: Configuration dictionary
        filepath: Path to save the config
        indent: JSON indentation
        
    Returns:
        True if successful, False otherwise
        
    Example:
        >>> save_config({"debug": True}, "config.json")
        True
    """
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=indent, ensure_ascii=False)
        return True
    except IOError:
        return False


def merge_configs(base: Dict, override: Dict) -> Dict:
    """
    Merge two configuration dictionaries.
    
    Args:
        base: Base configuration
        override: Override configuration
        
    Returns:
        Merged configuration
        
    Example:
        >>> merge_configs({"a": 1}, {"b": 2})
        {'a': 1, 'b': 2}
    """
    result = base.copy()
    
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = merge_configs(result[key], value)
        else:
            result[key] = value
    
    return result


def validate_config(config: Dict, required_keys: List[str]) -> tuple:
    """
    Validate configuration has required keys.
    
    Args:
        config: Configuration dictionary
        required_keys: List of required key paths (dot notation)
        
    Returns:
        Tuple of (is_valid, missing_keys)
        
    Example:
        >>> validate_config({"db": {"host": "localhost"}}, ["db.host"])
        (True, [])
    """
    missing = []
    
    for key_path in required_keys:
        value = get_nested_value(config, key_path)
        if value is None:
            missing.append(key_path)
    
    return (len(missing) == 0, missing)


def get_nested_value(config: Dict, key_path: str, default: Any = None) -> Any:
    """
    Get a nested value from config using dot notation.
    
    Args:
        config: Configuration dictionary
        key_path: Key path in dot notation (e.g., "database.host")
        default: Default value if key not found
        
    Returns:
        Value at the key path or default
        
    Example:
        >>> get_nested_value({"db": {"host": "localhost"}}, "db.host")
        'localhost'
    """
    keys = key_path.split('.')
    value = config
    
    for key in keys:
        if isinstance(value, dict) and key in value:
            value = value[key]
        else:
            return default
    
    return value


def set_nested_value(config: Dict, key_path: str, value: Any) -> Dict:
    """
    Set a nested value in config using dot notation.
    
    Args:
        config: Configuration dictionary
        key_path: Key path in dot notation
        value: Value to set
        
    Returns:
        Updated configuration
        
    Example:
        >>> set_nested_value({}, "db.host", "localhost")
        {'db': {'host': 'localhost'}}
    """
    keys = key_path.split('.')
    result = config.copy()
    current = result
    
    for key in keys[:-1]:
        if key not in current or not isinstance(current[key], dict):
            current[key] = {}
        current = current[key]
    
    current[keys[-1]] = value
    return result

