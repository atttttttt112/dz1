import json, os, xml.etree.ElementTree as ET
import yaml, msgpack, cbor2, profile_pb2
from data import PROFILE

results = []
j = json.dumps(PROFILE, ensure_ascii=False, indent=2).encode("utf-8")
results.append(("JSON", len(j), "Да", "Нет"))

def to_xml(tag, value):
    elem = ET.Element(tag)
    for k, v in value.items():
        if isinstance(v, dict):
            elem.append(to_xml(k, v))
        elif isinstance(v, list):
            le = ET.SubElement(elem, k)
            for item in v:
                ET.SubElement(le, "item").text = str(item)
        else:
            ET.SubElement(elem, k).text = str(v)
    return elem

x = ET.tostring(to_xml("profile", PROFILE), encoding="utf-8")
results.append(("XML", len(x), "Да", "Нет"))
y = yaml.safe_dump(PROFILE, allow_unicode=True, sort_keys=False).encode("utf-8")
results.append(("YAML", len(y), "Да", "Нет"))
m = msgpack.packb(PROFILE, use_bin_type=True)
results.append(("MessagePack", len(m), "Нет", "Нет"))
c = cbor2.dumps(PROFILE)
results.append(("CBOR", len(c), "Нет", "Нет"))
p = profile_pb2.Profile()
p.id, p.name, p.age, p.is_student = PROFILE["id"], PROFILE["name"], PROFILE["age"], PROFILE["is_student"]
p.courses.extend(PROFILE["courses"])
p.address.city, p.address.zip = PROFILE["address"]["city"], PROFILE["address"]["zip"]
pb = p.SerializeToString()
results.append(("Protobuf", len(pb), "Нет", "Да"))

print(f"{'Формат':<14} {'Размер (байт)':>14} {'Читаем?':>10}")
print("-" * 42)
for name, size, readable, schema in results:
    print(f"{name:<14} {size:>14} {readable:>10}")
os.makedirs("received", exist_ok=True)
with open("received/report.json", "w", encoding="utf-8") as f:
    json.dump([{"format": n, "wire_size_bytes": s} for n,s,_,_ in results], f, ensure_ascii=False, indent=2)
print("Отчёт сохранён: received/report.json")
