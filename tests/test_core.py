"""
Tests for core configuration functions
"""

import unittest
import tempfile
import os
from configmanager import (
    load_config,
    save_config,
    merge_configs,
    validate_config,
    get_nested_value,
    set_nested_value
)


class TestLoadConfig(unittest.TestCase):
    def test_load_existing(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            f.write('{"key": "value"}')
            f.flush()
            config = load_config(f.name)
            self.assertEqual(config.get("key"), "value")
            os.unlink(f.name)
    
    def test_load_missing(self):
        config = load_config("nonexistent.json", {"default": True})
        self.assertTrue(config.get("default"))


class TestMergeConfigs(unittest.TestCase):
    def test_simple_merge(self):
        result = merge_configs({"a": 1}, {"b": 2})
        self.assertEqual(result, {"a": 1, "b": 2})
    
    def test_nested_merge(self):
        base = {"db": {"host": "localhost"}}
        override = {"db": {"port": 5432}}
        result = merge_configs(base, override)
        self.assertEqual(result["db"]["host"], "localhost")
        self.assertEqual(result["db"]["port"], 5432)


class TestValidateConfig(unittest.TestCase):
    def test_valid(self):
        config = {"db": {"host": "localhost"}}
        is_valid, missing = validate_config(config, ["db.host"])
        self.assertTrue(is_valid)
    
    def test_missing_key(self):
        config = {"db": {}}
        is_valid, missing = validate_config(config, ["db.host"])
        self.assertFalse(is_valid)
        self.assertIn("db.host", missing)


class TestNestedValue(unittest.TestCase):
    def test_get_nested(self):
        config = {"db": {"host": "localhost"}}
        self.assertEqual(get_nested_value(config, "db.host"), "localhost")
    
    def test_set_nested(self):
        result = set_nested_value({}, "db.host", "localhost")
        self.assertEqual(result["db"]["host"], "localhost")


if __name__ == "__main__":
    unittest.main()

