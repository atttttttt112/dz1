import yaml
from data import PROFILE

encoded = yaml.safe_dump(PROFILE, allow_unicode=True, sort_keys=False)
print("=== YAML ===")
print(encoded)
print("Размер:", len(encoded.encode("utf-8")), "байт")
restored = yaml.safe_load(encoded)
assert restored == PROFILE
print("Десериализация успешна:", restored["name"])
