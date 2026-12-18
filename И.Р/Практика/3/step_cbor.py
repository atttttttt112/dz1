import cbor2
from data import PROFILE

packed = cbor2.dumps(PROFILE)
print("=== CBOR ===")
print("HEX:", packed.hex())
print("Размер:", len(packed), "байт")
restored = cbor2.loads(packed)
assert restored == PROFILE
print("Десериализация успешна:", restored["name"])
