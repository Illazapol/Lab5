import json
from pathlib import Path


class _Node:
    def __init__(self, key, value=None):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BSTree:
    def __init__(self):
        self.root = None

    def insert(self, key, value=None):
        if self.root is None:
            self.root = _Node(key, value)
            return
        curr = self.root
        while True:
            if key < curr.key:
                if curr.left is None:
                    curr.left = _Node(key, value)
                    return
                curr = curr.left
            elif key > curr.key:
                if curr.right is None:
                    curr.right = _Node(key, value)
                    return
                curr = curr.right
            else:
                curr.value = value
                return

    def _to_list(self, node, result):
        if node is None:
            return
        result.append({"key": node.key, "value": node.value})
        self._to_list(node.left, result)
        self._to_list(node.right, result)

    def save_to_json(self, file_path):
        path = Path(file_path)
        data = []
        self._to_list(self.root, data)
        with path.open("w", encoding="utf-8") as f:  # обов'язково Path та encoding="utf-8"
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_from_json(self, file_path):
        path = Path(file_path)
        try:
            with path.open("r", encoding="utf-8") as f:
                data = json.load(f)
            self.root = None
            for item in data:
                self.insert(item["key"], item["value"])
        except (OSError, json.JSONDecodeError, KeyError, TypeError) as e:
            raise ValueError(f"Помилка читання JSON: {e}")