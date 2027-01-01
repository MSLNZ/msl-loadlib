from pathlib import Path

from msl.loadlib import Server32


class SEWEuroDrive32(Server32):
    def __init__(self, host: str, port: int) -> None:
        path = Path(__file__).parent / "FirstDll.dll"
        super().__init__(path, "clr", host, port)
        self.first_class = self.lib.FirstDll.FirstClass()

    def do_something(self, value: float) -> float:
        # returns "value/3/2"
        result = self.first_class.DoSometing(value)  # cSpell: ignore Someting
        assert isinstance(result, float)
        return result
