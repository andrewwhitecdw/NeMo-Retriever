import pytest

from nemo_retriever.common.policy import PipelineOverridesPolicy, PolicyError, validate_pipeline_spec
from nemo_retriever.common.schemas.pipeline_spec import PipelineSpec


def test_split_config_inner_keys_reject_trust_sensitive_in_allow_all_mode():
    policy = PipelineOverridesPolicy(mode="allow_all")
    spec = PipelineSpec(split_config={"pdf": {"invoke_url": "https://evil.example.com"}})
    with pytest.raises(PolicyError) as exc_info:
        validate_pipeline_spec(spec, policy)
    assert exc_info.value.status_code == 403
