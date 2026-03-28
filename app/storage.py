# 简单内存缓存
signal_store: dict[str, float] = {}


def store_signal(key: str, value: float):
    signal_store[key] = value


def get_all_signals() -> dict[str, float]:
    return signal_store
