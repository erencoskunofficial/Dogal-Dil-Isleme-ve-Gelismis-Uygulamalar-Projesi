import json
import os
import sys
from pathlib import Path

import pytest

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK))

from uygulama import ayarlar  # noqa: E402  (deneyler/ yollarını da ekler)

FAZ5 = KOK / "deneyler" / "sonuclar" / "faz5"


def jsonl(yol: Path) -> list[dict]:
    return [json.loads(s) for s in yol.read_text(encoding="utf-8").splitlines() if s.strip()]


@pytest.fixture(scope="session")
def faz5_baglam() -> dict[str, list[dict]]:
    """Faz 5'te modellere verilen bağlam: soru_id → ilk 5 fıkra."""
    return {k["soru_id"]: k["kaynaklar"] for k in jsonl(FAZ5 / "baglam.jsonl")}


@pytest.fixture(scope="session")
def sorular() -> list[dict]:
    import faz3_baseline as f3
    return f3.sorulari_oku()


def pytest_collection_modifyitems(config, items):
    if os.environ.get("CANLI_TEST") == "1":
        return
    atla = pytest.mark.skip(reason="gerçek OpenAI çağrısı; çalıştırmak için CANLI_TEST=1")
    for oge in items:
        if "canli" in oge.keywords:
            oge.add_marker(atla)
