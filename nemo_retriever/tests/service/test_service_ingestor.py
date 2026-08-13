def test_vdb_upload_records_stage_in_pipeline_spec():
    from nemo_retriever.service.service_ingestor import ServiceIngestor

    ingestor = ServiceIngestor()
    ingestor.vdb_upload()

    assert "vdb_upload" in ingestor._pipeline_spec["stage_order"]
    assert ingestor._pipeline_spec["vdb_upload_params"] == {}
