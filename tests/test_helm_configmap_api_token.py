# SPDX-FileCopyrightText: Copyright (c) 2024 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

"""Verify that serviceConfig.auth.apiToken is rendered safely in the ConfigMap YAML."""

import os
import subprocess
import tempfile
from pathlib import Path

import pytest
import yaml

HELM_DIR = Path(__file__).parents[1] / "nemo_retriever" / "helm"


def _render(values: dict) -> str:
    """Render the configmap template with the given Helm values."""
    if not (HELM_DIR / "Chart.yaml").exists():
        pytest.skip("Helm chart not present in this checkout")

    with tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False) as f:
        yaml.safe_dump(values, f)
        values_file = f.name

    try:
        result = subprocess.run(
            [
                "helm",
                "template",
                "test",
                str(HELM_DIR),
                "--values",
                values_file,
                "--show-only",
                "templates/configmap.yaml",
            ],
            capture_output=True,
            text=True,
            check=True,
        )
    finally:
        os.unlink(values_file)

    return result.stdout


def _extract_service_config(rendered: str) -> dict:
    """Parse the embedded retriever-service.yaml from the rendered ConfigMap."""
    documents = list(yaml.safe_load_all(rendered))
    config_doc = next(doc for doc in documents if doc.get("kind") == "ConfigMap")
    return yaml.safe_load(config_doc["data"]["retriever-service.yaml"])


def test_api_token_with_yaml_metacharacters_is_quoted():
    token = " Bearer:token#with:special chars "
    values = {
        "serviceConfig": {
            "auth": {"enabled": True, "apiToken": token, "allowInsecureInlineApiToken": True}
        }
