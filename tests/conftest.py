"""Pytest fixtures for unit tests."""

from __future__ import annotations

import pytest


@pytest.fixture
def mock_manifest():
    return {
        "schema_version": "1.0",
        "tool_id": "matched-null-gene-set-generator",
        "title": "Matched Null Gene Set Generator",
        "description": "Generate confound-matched random gene sets as negative controls.",
        "input": {
            "type": "object",
            "required": ["gene_list"],
            "properties": {
                "gene_list": {"type": "string"},
                "organism": {"type": "string", "default": "human"},
                "null_set_count": {"type": "integer", "default": 10},
            },
        },
        "examples": [
            {
                "name": "human_example",
                "input": {
                    "gene_list": "TP53\nBRCA1\nEGFR\nMYC\nKRAS",
                    "organism": "human",
                    "null_set_count": 3,
                    "seed": 42,
                    "match_expression": True,
                    "match_length": True,
                    "match_gc": True,
                },
                "output": {"ready": True},
            }
        ],
    }


@pytest.fixture
def mock_run_response():
    return {
        "run_id": "run_test_matched_null_123",
        "status": "completed",
        "result": {
            "ready": True,
            "seed": 42,
            "query_size": 5,
            "matched_query_count": 5,
            "not_found_count": 0,
            "null_sets": [
                {"name": "NULL_SET_1", "genes": ["COPB2", "FNDC1", "CUL5"]},
                {"name": "NULL_SET_2", "genes": ["LCT", "MIOS", "EAPP"]},
                {"name": "NULL_SET_3", "genes": ["PLPBP", "NFATC2IP", "FBXL6"]},
            ],
            "gmt_export": "NULL_SET_1\tNA\tCOPB2\tFNDC1\tCUL5\n",
        },
        "error": None,
        "result_url": "https://tools.example.com/api/tools/v1/runs/run_test_matched_null_123",
        "permalink": "https://tools.example.com/r/run_test_matched_null_123",
    }
