import socket, json
import msgpack, cbor2
import profile_pb2
from data import PROFILE

HOST, PORT = "127.0.0.1", 9999
FMT = "json"  # Меняйте на msgpack, cbor или protobuf

if FMT == "json":
    payload = json.dumps(PROFILE, ensure_ascii=False).encode("utf-8")
    code = b"J"
elif FMT == "msgpack":
    payload, code = msgpack.packb(PROFILE, use_bin_type=True), b"M"
elif FMT == "cbor":
    payload, code = cbor2.dumps(PROFILE), b"C"
elif FMT == "protobuf":
    p = profile_pb2.Profile()
    p.id, p.name, p.age, p.is_student = PROFILE["id"], PROFILE["name"], PROFILE["age"], PROFILE["is_student"]
    p.courses.extend(PROFILE["courses"])
    p.address.city = PROFILE["address"]["city"]
    p.address.zip = PROFILE["address"]["zip"]
    payload, code = p.SerializeToString(), b"P"
else:
    raise ValueError("Неизвестный формат")

print(f"Отправка в формате {FMT}, размер: {len(payload)} байт")
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))
    client.sendall(code)
    client.sendall(len(payload).to_bytes(4, "big"))
    client.sendall(payload)
print("Отправлено.")
