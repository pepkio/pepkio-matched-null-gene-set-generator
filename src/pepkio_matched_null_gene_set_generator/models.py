# SPDX-License-Identifier: MIT
"""Typed API request/response models."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from .exceptions import PepkioAPIError


class MatchedNullInput(BaseModel):
    """Input parameters for the matched-null-gene-set-generator tool."""

    model_config = ConfigDict(extra="allow")

    gene_list: str = Field(
        ...,
        description="Newline- or comma-separated gene symbols or Ensembl IDs (max 500)",
    )
    organism: Literal["human", "mouse", "rat", "zebrafish", "fly", "worm", "yeast"] = "human"
    output_id_type: Literal["symbol", "ensembl"] = "symbol"
    sort_output: bool = True
    match_expression: bool = True
    match_length: bool = True
    match_gc: bool = True
    match_biotype: bool = False
    bin_resolution: Literal[3, 5, 10] = 3
    sampling_with_replacement: bool = False
    null_set_count: int = Field(default=10, ge=1, le=50)
    seed: int | None = None
    custom_background: str | None = None
    background_is_custom: bool = False
    tab: Literal["generator", "history"] | None = None


class RunOptions(BaseModel):
    """Optional fields for POST .../run."""

    idempotency_key: str | None = None
    label: str | None = None


class RunResult(BaseModel):
    """Tool run response envelope."""

    model_config = ConfigDict(extra="allow")

    run_id: str
    status: str
    result: dict[str, Any] | None = None
    error: dict[str, Any] | None = None
    result_url: str | None = None
    permalink: str | None = None
    duration_ms: int | None = None

    def raise_for_error(self) -> None:
        """Raise PepkioAPIError if the run response includes an error field."""
        if self.error is None:
            return
        err = self.error
        raise PepkioAPIError(
            err.get("message", "Tool run failed"),
            code=err.get("code"),
            details=err.get("details") if isinstance(err.get("details"), dict) else {},
            response_body={"run_id": self.run_id, "status": self.status, "error": self.error},
        )


def parse_run_response(data: dict[str, Any]) -> RunResult:
    """Parse a run API JSON body into RunResult."""
    return RunResult.model_validate(data)
