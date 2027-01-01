import os
import time

from msl.loadlib import Client64, Server32

if Server32.is_interpreter():
    from unittest.mock import Mock

    skipif_no_server32 = Mock()
else:
    from conftest import skipif_no_server32


class ShutdownHangs(Server32):
    def __init__(self, host: str, port: int) -> None:
        path = os.path.join(Server32.examples_dir(), "cpp_lib32")  # noqa: PTH118
        super().__init__(path, "cdll", host, port)

    def add(self, x: int, y: int) -> int:
        result = self.lib.add(x, y)
        assert isinstance(result, int)
        return result

    def shutdown_handler(self) -> None:  # ty: ignore[missing-override-decorator]
        time.sleep(999)


@skipif_no_server32
def test_killed() -> None:
    import pytest  # noqa: PLC0415

    class Hangs(Client64):
        def __init__(self) -> None:
            super().__init__(__file__)

        def add(self, x: int, y: int) -> int:
            reply = self.request32("add", x, y)
            assert isinstance(reply, int)
            return reply

    with Hangs() as hangs:
        assert hangs.add(1, 1) == 2
        with pytest.warns(UserWarning, match=r"killed the 32-bit server using brute force") as warn_info:
            _ = hangs.shutdown_server32(kill_timeout=2)

        assert len(warn_info.list) == 1
        assert warn_info.list[0].filename == __file__
        assert warn_info.list[0].lineno == 44  # occurs at hangs.shutdown_server32 above
