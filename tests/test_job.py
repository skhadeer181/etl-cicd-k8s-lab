import job
from etl_framework import ExitCode


def test_missing_env_returns_config_error(monkeypatch):
    monkeypatch.delenv("ENV", raising=False)
    assert job.main() == ExitCode.CONFIG_ERROR


def test_with_env_returns_ok(monkeypatch):
    monkeypatch.setenv("ENV", "DEV")
    assert job.main() == ExitCode.OK