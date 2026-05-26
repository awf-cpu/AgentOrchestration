import pytest
from unittest.mock import MagicMock, patch
from src.sdk.client import OrchestratorClient


def test_register_agent_valid_name():
    client = OrchestratorClient(api_key="test-key")
    with patch.object(client, "_request") as mock_request:
        mock_request.return_value = {"status": "success"}
        
        # Test with a valid name that needs trimming
        res = client.register_agent("  my-agent-name  ", "worker.processor")
        
        assert res == {"status": "success"}
        mock_request.assert_called_once_with(
            "POST", 
            "/agents", 
            {
                "name": "my-agent-name",
                "agent_type": "worker.processor",
                "config": {}
            }
        )


def test_register_agent_empty_name():
    client = OrchestratorClient(api_key="test-key")
    with pytest.raises(ValueError, match="Agent name cannot be empty or whitespace-only."):
        client.register_agent("", "worker.processor")


def test_register_agent_whitespace_name():
    client = OrchestratorClient(api_key="test-key")
    with pytest.raises(ValueError, match="Agent name cannot be empty or whitespace-only."):
        client.register_agent("    ", "worker.processor")


def test_register_agent_none_name():
    client = OrchestratorClient(api_key="test-key")
    with pytest.raises(ValueError, match="Agent name cannot be empty or whitespace-only."):
        client.register_agent(None, "worker.processor")
