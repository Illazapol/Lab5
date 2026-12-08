import json
from datetime import datetime
from pathlib import Path


class MyHashTable:
    def __init__(self, size=16):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def _hash(self, key):
        return hash(key) % self.size

    def _rotate_log_if_needed(self, log_path=Path("history.log"), max_bytes=1024):
        if log_path.exists() and log_path.stat().st_size > max_bytes:  # обов'язкова ротація логу через pathlib
            log_path.rename(Path("history.log.old"))
            log_path.touch()

    def put(self, key, value):
        index = self._hash(key)
        for pair in self.buckets[index]:
            if pair[0] == key:
                pair[1] = value
                break
        else:
            self.buckets[index].append([key, value])

        self._rotate_log_if_needed()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("history.log", "a", encoding="utf-8") as f:  # обов'язковий формат запису в history.log
            f.write(f"[{timestamp}] Додано елемент: Ключ={key}\n")

    def get(self, key):
        index = self._hash(key)
        for k, v in self.buckets[index]:
            if k == key:
                return v
        raise KeyError(key)

    def save_to_json(self, file_path):
        path = Path(file_path)
        items = []
        for bucket in self.buckets:
            for k, v in bucket:
                items.append({"key": k, "value": v})  # обов'язковий формат списку словників
        with path.open("w", encoding="utf-8") as f:
            json.dump(items, f, ensure_ascii=False, indent=2)

    def load_from_json(self, file_path):
        path = Path(file_path)
        try:
            with path.open("r", encoding="utf-8") as f:
                items = json.load(f)
            self.__init__(self.size)
            for item in items:
                self.put(item["key"], item["value"])
        except (OSError, json.JSONDecodeError, KeyError, TypeError) as e:  # обов'язкова обробка відсутнього/пошкодженого файлу
            raise ValueError(f"Помилка читання JSON: {e}")