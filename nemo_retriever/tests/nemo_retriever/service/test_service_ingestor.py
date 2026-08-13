# SPDX-FileCopyrightText: Copyright (c) 2024-26, NVIDIA CORPORATION & AFFILIATES.
# SPDX-License-Identifier: Apache-2.0

from nemo_retriever.service.service_ingestor import ServiceIngestor


def test_vdb_upload_records_stage():
    ingestor = ServiceIngestor()
    ingestor.vdb_upload({"collection_name": "test_collection"})
    assert "vdb_upload_params" in ingestor._pipeline_spec
    assert ingestor._pipeline_spec["vdb_upload_params"] == {"collection_name": "test_collection"}
    assert "vdb_upload" in ingestor._pipeline_spec["stage_order"]
    assert ingestor._pipeline_spec["stage_order"].count("vdb_upload") == 1
