import pytest
from pydantic import ValidationError

from agent.config import Settings


def test_error_message_does_not_leak_the_key() -> None:
    # Any validation error (here: model is missing) must not echo the key.
    with pytest.raises(ValidationError) as error:
        Settings(_env_file=None, provider="anthropic", api_key="sk-ant-secret")
    assert "sk-ant-secret" not in str(error.value)
