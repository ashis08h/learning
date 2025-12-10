import threading


class Doubleton:

    __instance = None
    __lock = threading.Lock()
    __count = 0

    def __new__(cls):
        with cls.__lock:
            if cls.__count < 2:
                cls.__instance = super().__new__(cls)
                cls.__count += 1
        return cls.__instance


d11 = Doubleton()
d12 = Doubleton()
d13 = Doubleton()

print(d11 is d12)
print(d12 is d13)
print(d13 is d11)
