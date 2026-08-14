# pepkio-matched-null-gene-set-generator

Python client for the Pepkio **Matched Null Gene Set Generator** tool.

## Installation

```bash
pip install pepkio-matched-null-gene-set-generator
```

## Quick Start

```python
from pepkio_matched_null_gene_set_generator import PepkioClient, MatchedNullInput

client = PepkioClient(api_key="your_api_key")

# Using typed input model
inp = MatchedNullInput(
    gene_list="TP53\nBRCA1\nEGFR\nMYC\nKRAS",
    organism="human",
    null_set_count=3,
    seed=42,
    match_expression=True,
    match_length=True,
    match_gc=True,
)
result = client.run(inp)
print("Run ID:", result.run_id)
print("Status:", result.status)
print("GMT Export:", result.result.get("gmt_export"))
```

## CLI Usage

```bash
pepkio-matched-null-gene-set-generator manifest
pepkio-matched-null-gene-set-generator run --example human_example
```
