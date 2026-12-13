import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "lib"))
from quality_gate import check_freshness, check_volume  # noqa: E402

NOW = dt.datetime(2026, 1, 2, 6, 0)


def test_freshness():
    assert check_freshness(NOW - dt.timedelta(hours=2), NOW, 26) is None
    assert "stale" in check_freshness(NOW - dt.timedelta(hours=30), NOW, 26)
    assert check_freshness(None, NOW, 26) == "no data"


def test_volume():
    assert check_volume(100, 120) is None
    assert "volume drop" in check_volume(10, 120)
    assert check_volume(0, 0) is None
