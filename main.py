import pickle
from pathlib import Path
from rich.console import Console
from structures import MyHashTable, BSTree

console = Console()


def save_snapshot(obj, file_path):
    with Path(file_path).open("wb") as f:  # обов'язковий бінарний запис у .pkl
        pickle.dump(obj, f)


def load_snapshot(file_path):
    try:
        with Path(file_path).open("rb") as f:
            return pickle.load(f)
    except (OSError, pickle.UnpicklingError) as e:
        raise ValueError(f"Помилка завантаження зніпка: {e}")


console.print("Імпорт модулів виконано", style="green")

console.print("Початок тестування MyHashTable", style="yellow")
ht = MyHashTable()
console.print("Створено екземпляр MyHashTable", style="green")
ht.put("a", 1)
ht.put("b", 2)

try:
    ht.get("missing")
except KeyError:
    console.print("Помилка: ключ не знайдено", style="red")

console.print("Початок запису у файл hashtable.json", style="yellow")
ht.save_to_json("hashtable.json")
ht_loaded = MyHashTable()
ht_loaded.load_from_json("hashtable.json")

console.print("Початок тестування BSTree", style="yellow")
tree = BSTree()
console.print("Створено екземпляр BSTree", style="green")
for k, v in [(10, "root"), (5, "left"), (15, "right")]:
    tree.insert(k, v)
tree.save_to_json("tree.json")
tree_loaded = BSTree()
tree_loaded.load_from_json("tree.json")

console.print("Початок збереження та відновлення Pickle-зніпка", style="yellow")
save_snapshot(tree, "tree_snapshot.pkl")
restored_tree = load_snapshot("tree_snapshot.pkl")
assert restored_tree.root.key == 10 and restored_tree.root.left.key == 5 and restored_tree.root.right.key == 15
console.print("Зніпок відновлено, дані та зв'язки збережено", style="green")