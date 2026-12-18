import xml.etree.ElementTree as ET
from data import PROFILE

def dict_to_xml(tag, value):
    elem = ET.Element(tag)
    for key, val in value.items():
        if isinstance(val, dict):
            elem.append(dict_to_xml(key, val))
        elif isinstance(val, list):
            list_elem = ET.SubElement(elem, key)
            for item in val:
                ET.SubElement(list_elem, "item").text = str(item)
        else:
            ET.SubElement(elem, key).text = str(val)
    return elem

root = dict_to_xml("profile", PROFILE)
encoded = ET.tostring(root, encoding="unicode")
print("=== XML ===")
print(encoded)
print("Размер:", len(encoded.encode("utf-8")), "байт")
parsed = ET.fromstring(encoded)
print("Имя пользователя:", parsed.find("name").text)
