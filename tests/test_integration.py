"""Integration tests against live Pepkio Tools API."""

from __future__ import annotations

import os

import pytest
from dotenv import load_dotenv

from pepkio_matched_null_gene_set_generator.client import PepkioClient
from pepkio_matched_null_gene_set_generator.config import TOOL_ID

# Load .env file from working directory or parent directories if present
load_dotenv()

ENVIRONMENTS = [
    ("local", "https://tools.localtest.me"),
    ("production", "https://tools.pepkio.com"),
]


def _api_key_for(base_url: str) -> str | None:
    if "localtest.me" in base_url:
        return os.getenv("LOCAL_PEPKIO_API_KEY") or os.getenv("PEPKIO_API_KEY")
    return os.getenv("PEPKIO_API_KEY")


@pytest.fixture(params=ENVIRONMENTS, ids=["local", "production"])
def live_client(request):
    env_name, base_url = request.param
    api_key = _api_key_for(base_url)
    if not api_key:
        pytest.skip(f"No API key for {env_name} (set LOCAL_PEPKIO_API_KEY or PEPKIO_API_KEY)")
    try:
        with PepkioClient(api_key=api_key, base_url=base_url) as client:
            # Check connectivity
            client.get_manifest()
            yield client
    except Exception as exc:
        pytest.skip(f"Environment {env_name} ({base_url}) unreachable: {exc}")


def test_get_manifest(live_client: PepkioClient):
    manifest = live_client.get_manifest(refresh=True)
    assert manifest["tool_id"] == TOOL_ID
    names = live_client.list_examples()
    assert "human_example" in names


def test_run_human_example(live_client: PepkioClient):
    inp = live_client.get_example_input("human_example")
    result = live_client.run(inp)
    assert result.status == "completed"
    assert result.run_id
    assert result.permalink
    assert result.result is not None
    assert result.result.get("ready") is True
    assert isinstance(result.result.get("null_sets"), list)
    assert len(result.result["null_sets"]) == 3
    assert result.result.get("error") is None
