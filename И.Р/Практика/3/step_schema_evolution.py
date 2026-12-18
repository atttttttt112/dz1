import profile_pb2

# Создаём старое сообщение без поля email и сохраняем его.
old = profile_pb2.Profile(id=42, name="Артём", age=19)
old.address.city = "Москва"
old_bytes = old.SerializeToString()

# Новая версия схемы содержит поле email; старые байты читаются без ошибки.
new = profile_pb2.Profile()
new.ParseFromString(old_bytes)
print("Имя:", new.name)
print("Email (новое поле):", repr(new.email))
