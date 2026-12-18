import json
from data import PROFILE

encoded = json.dumps(PROFILE, ensure_ascii=False, indent=2)
print("=== JSON ===")
print(encoded)
print("Размер:", len(encoded.encode("utf-8")), "байт")
restored = json.loads(encoded)
assert restored == PROFILE
print("Десериализация успешна:", restored["name"])
