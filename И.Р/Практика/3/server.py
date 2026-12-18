import socket, os, json
import msgpack, cbor2
import profile_pb2

HOST, PORT = "127.0.0.1", 9999
EXT = {"json": "json", "msgpack": "msgpack", "cbor": "cbor", "protobuf": "pb"}

def decode(payload, fmt):
    if fmt == "json":
        return json.loads(payload.decode("utf-8"))
    if fmt == "msgpack":
        return msgpack.unpackb(payload, raw=False)
    if fmt == "cbor":
        return cbor2.loads(payload)
    if fmt == "protobuf":
        p = profile_pb2.Profile()
        p.ParseFromString(payload)
        return {"id": p.id, "name": p.name, "courses": list(p.courses)}
    raise ValueError("Неизвестный формат")

def recv_exact(conn, count):
    data = b""
    while len(data) < count:
        chunk = conn.recv(count - len(data))
        if not chunk:
            raise ConnectionError("Соединение закрыто раньше времени")
        data += chunk
    return data

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)
    print(f"Сервер слушает {HOST}:{PORT}...")
    conn, addr = server.accept()
    with conn:
        print("Подключился:", addr)
        fmt_code = recv_exact(conn, 1)
        formats = {b"J": "json", b"M": "msgpack", b"C": "cbor", b"P": "protobuf"}
        fmt = formats[fmt_code]
        length = int.from_bytes(recv_exact(conn, 4), "big")
        payload = recv_exact(conn, length)
        print(f"\\n=== Получено {len(payload)} байт, формат: {fmt} ===")
        print("HEX:", payload.hex())
        try:
            print("TEXT:", payload.decode("utf-8"))
        except UnicodeDecodeError:
            print("TEXT: <не текст, бинарные данные>")
        data = decode(payload, fmt)
        print("DATA:", data)
        os.makedirs("received", exist_ok=True)
        path = f"received/message_{fmt}.{EXT[fmt]}"
        with open(path, "wb") as f:
            f.write(payload)
        print(f"[СОХРАНЕНО] {path}")
