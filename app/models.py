from pydantic import BaseModel


class SignalRequest(BaseModel):
    symbols: list[str]
    include_volume: bool | None = False
