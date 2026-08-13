# SPDX-FileCopyrightText: Copyright (c) 2024-26, NVIDIA CORPORATION & AFFILIATES.
# All rights reserved.
# SPDX-License-Identifier: Apache-2.0

import pytest

from nemo_retriever.service.service_ingestor import ServiceIngestor


def test_upload_failed_is_counted_and_returned(capsys, monkeypatch):
    """An upload_failed event must appear in the result list and progress."""
    ingestor = ServiceIngestor(documents=["dummy.pdf"])
    events = [
        {"event": "job_created", "job_id": "job-123"},
        {"event": "upload_failed", "filename": "bad.pdf", "error": "boom", "job_id": "job-123"},
    ]
    monkeypatch.setattr(ingestor, "ingest_stream", lambda **kwargs: iter(events))

    result = ingestor.ingest(return_results=False)

    assert len(result) == 1
    assert result[0]["event"] == "upload_failed"
    assert result[0]["filename"] == "bad.pdf"
    assert result.failures == [("bad.pdf", "upload failed: boom")]

    captured = capsys.readouterr()
    assert "Failed: 1" in captured.out
    # progress line should be terminated with a newline even when
    # there were no successful uploads/completions
