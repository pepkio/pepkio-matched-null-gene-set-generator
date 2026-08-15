# Pepkio Matched Null Gene Set Generator

Generate confound-matched random gene sets as negative controls for GSEA, fgsea, clusterProfiler, and pathway enrichment analyses in Python and via web interface.

# Overview

Gene Set Enrichment Analysis (GSEA), Over-Representation Analysis (ORA), and network enrichment workflows frequently suffer from false-positive discoveries caused by technical and biological confounders. In high-throughput RNA-seq, single-cell transcriptomics, and functional genomics, query gene sets are often biased in gene length (longer transcripts accumulate more reads), GC content (influencing PCR amplification and sequencing depth), baseline expression level (highly expressed housekeeping genes are disproportionately detected), or gene biotype.

When researchers construct empirical null distributions by drawing naive uniformly random gene sets from the whole genome, the null sets fail to reflect these structural biases. Consequently, conventional statistical tests may assign statistical significance to non-specific length or expression artifacts rather than genuine pathway perturbations.

The **Pepkio Matched Null Gene Set Generator** solves this fundamental challenge by creating empirical negative control gene sets that precisely mirror the covariate distributions of a target query gene list. By partitioning background genomes into multi-dimensional feature bins across expression, transcript length, GC percentage, and biotype, the tool samples matched null sets with rigorous balance evaluation using Standardized Mean Difference (SMD) and Kolmogorov-Smirnov (KS) statistics.

The hosted interactive web version is available at the [Pepkio Matched Null Gene Set Generator](https://www.pepkio.com/tools/matched-null-gene-set-generator) web application for immediate analysis in any browser. A standalone Python library and command-line interface (CLI) are provided in this repository for automated bioinformatic pipelines and workflow integration.

Common search terms and alternative names for this tool include matched null gene set generator, negative control gene sets, confounder-matched gene sets, GSEA bias correction, fgsea empirical null, gene length matching tool, expression-matched background, clusterProfiler negative control, and pathway enrichment permutation control.

# Features

- **Multi-Covariate Confounder Matching**: Match query gene lists simultaneously on baseline expression level, transcript length, GC percentage, and gene biotype.
- **Adaptive Multi-Dimensional Binning**: Support for tercile (3 bins), quintile (5 bins), and decile (10 bins) resolution for flexible balance vs. sample pool trade-offs.
- **Statistical Balance Metrics**: Automatic calculation of Standardized Mean Difference (SMD) and Kolmogorov-Smirnov (KS) test statistics to verify covariate balance (SMD < 0.1 benchmark).
- **Multi-Organism Support**: Pre-indexed reference genome backgrounds for 7 model organisms: *Homo sapiens* (human), *Mus musculus* (mouse), *Rattus norvegicus* (rat), *Danio rerio* (zebrafish), *Drosophila melanogaster* (fruit fly), *Caenorhabditis elegans* (nematode worm), and *Saccharomyces cerevisiae* (budding yeast).
- **Custom Background Upload**: Upload custom tissue-specific or study-specific expression matrices and background gene sets via CSV/TSV.
- **Standard Bioinformatic Exports**: Directly export matched null collections in Gene Matrix Transposed (GMT) format, CSV tables, and ready-to-run R (`fgsea`/`clusterProfiler`) or Python (`gseapy`) evaluation scripts.
- **Configurable Sampling Models**: Choose between sampling with replacement or sampling without replacement, and set deterministic random seeds for reproducible research.
- **Python API & CLI**: Full programmatic access via a clean Python client and command-line executable.

# Common Use Cases

- **GSEA and fgsea Empirical Calibration**: Generate 10–50 matched null gene sets to evaluate empirical False Discovery Rates (FDR) and ensure observed enrichment scores exceed confounder-matched background permutations.
- **Length & GC Bias Correction**: Construct negative control gene sets for long non-coding RNA (lncRNA) studies or high-GC genomic loci where transcript architecture introduces sequencing bias.
- **Cell-Type-Specific Expression Matching**: Match marker gene signatures against expression-stratified background genes to distinguish true functional programs from general high-expression transcriptomic programs.
- **CRISPR Screen Hit Validation**: Benchmark top hits from pooled CRISPR knockout or CRISPRi screens against length- and expression-matched random gene sets to control for cutting toxicity or copy-number amplifications.
- **Gene Ontology (GO) Over-Representation Controls**: Provide balanced gene sets to test whether GO term enrichment persists after controlling for gene family size and biotype distributions.

# Why This Tool Exists

Standard pathway enrichment tools assume a uniform null model where every gene in the background has equal probability of inclusion. However, decades of transcriptomic literature have established that:

1. **Gene Length Bias**: Longer genes have more reads, higher statistical power in differential expression analysis, and more annotated Gene Ontology terms.
2. **Expression Level Bias**: Highly expressed genes exhibit lower measurement variance and higher detection sensitivity across single-cell and bulk RNA-seq protocols.
3. **GC Content Bias**: Regions with extreme GC percentages experience uneven amplification, leading to variable coverage depths.

Naive random sampling produces null sets with average lengths and expression levels that differ markedly from the true query signature, leading to inflated false discovery rates. 

The **Pepkio Matched Null Gene Set Generator** eliminates this confounding by drawing negative control gene sets from stratified multi-dimensional covariate strata. Researchers can verify balance before conducting downstream testing, ensuring that pathway discoveries represent true biological mechanisms. Access the tool online via the [matched null gene set generator](https://www.pepkio.com/tools/matched-null-gene-set-generator) web app or integrate the Python client into your bioinformatics pipelines.

# Installation

Install the package from PyPI using `pip`:

```bash
pip install pepkio-matched-null-gene-set-generator
```

Or install using `uv`:

```bash
uv add pepkio-matched-null-gene-set-generator
```

Package metadata and releases are tracked on [PyPI](https://pypi.org/project/pepkio-matched-null-gene-set-generator/).

# Quick Start

### Python API Usage

Set your API key as an environment variable:

```bash
export PEPKIO_API_KEY="your_pepkio_api_key"
```

Generate confounder-matched null gene sets in Python:

```python
from pepkio_matched_null_gene_set_generator import PepkioClient

# Initialize client
with PepkioClient() as client:
    # 1. Run matched null gene set generation for a 5-gene query
    result = client.run({
        "gene_list": "TP53\nBRCA1\nEGFR\nMYC\nKRAS",
        "organism": "human",
        "null_set_count": 3,
        "seed": 42,
        "match_expression": True,
        "match_length": True,
        "match_gc": True,
        "bin_resolution": 3
    })

    print("Status:", result.status)
    print("Matched Query Genes:", result.result["matched_query_count"])
    print("Generated Null Sets:", len(result.result["null_sets"]))
    
    # 2. Print GMT export for use in GSEA/fgsea
    print("\n--- GMT Export ---")
    print(result.result["gmt_export"])

    # 3. Inspect balance metrics (Standardized Mean Difference)
    for balance_metric in result.result["balance"]:
        print(f"Feature: {balance_metric['feature']} | SMD: {balance_metric['smd']:.4f} | KS p-value: {balance_metric['ks_pvalue']:.4f}")
```

### Command Line Interface (CLI)

The package provides a command-line interface executable `pepkio-matched-null-gene-set-generator`:

```bash
# Display tool manifest and input schema
pepkio-matched-null-gene-set-generator manifest

# Run using the built-in human example
pepkio-matched-null-gene-set-generator run --example human_example

# Run with custom JSON parameters
pepkio-matched-null-gene-set-generator run --input-json '{
  "gene_list": "TP53,BRCA1,EGFR,MYC,KRAS",
  "organism": "human",
  "null_set_count": 5,
  "match_expression": true,
  "match_length": true,
  "seed": 123
}'
```

# Example Output

A successful run returns comprehensive balance diagnostics and structured exports:

```json
{
  "ready": true,
  "query_size": 5,
  "matched_query_count": 5,
  "not_found_count": 0,
  "null_sets": [
    {
      "set_id": "NULL_SET_01",
      "genes": ["CDK2", "ATM", "ERBB2", "FOS", "NRAS"]
    },
    {
      "set_id": "NULL_SET_02",
      "genes": ["CHEK2", "RAD51", "MET", "JUN", "HRAS"]
    },
    {
      "set_id": "NULL_SET_03",
      "genes": ["MDM2", "PALB2", "FGFR1", "MYCN", "BRAF"]
    }
  ],
  "balance": [
    {"feature": "log2_expression", "smd": 0.032, "ks_pvalue": 0.941, "balanced": true},
    {"feature": "transcript_length", "smd": 0.048, "ks_pvalue": 0.885, "balanced": true},
    {"feature": "gc_content", "smd": 0.021, "ks_pvalue": 0.982, "balanced": true}
  ],
  "gmt_export": "NULL_SET_01\thttps://www.pepkio.com/tools/matched-null-gene-set-generator\tCDK2\tATM\tERBB2\tFOS\tNRAS\nNULL_SET_02\thttps://www.pepkio.com/tools/matched-null-gene-set-generator\tCHEK2\tRAD51\tMET\tJUN\tHRAS\nNULL_SET_03\thttps://www.pepkio.com/tools/matched-null-gene-set-generator\tMDM2\tPALB2\tFGFR1\tMYCN\tBRAF\n",
  "methods_text": "Matched null gene sets were generated using the Pepkio Matched Null Gene Set Generator (https://www.pepkio.com/tools/matched-null-gene-set-generator) controlling for expression level, transcript length, and GC content across human reference background genes with tercile binning."
}
```

# Scientific Background

### Confounding Factors in Enrichment Analysis

In standard Over-Representation Analysis (hypergeometric/Fisher's exact test) or GSEA, genes are treated as interchangeable entities. However, gene sets exhibit distinct physical and functional properties:

- **Transcript Length**: $L_g = \text{length in base pairs of the canonical transcript}$. Longer genes generate more cDNA fragments during library preparation, leading to higher statistical power for differential expression.
- **GC Content**: $\text{GC}_g = \frac{\text{Count of G and C}}{\text{Total Base Pairs}}$. Extreme GC content biases PCR amplification curves.
- **Mean Expression**: $E_g = \log_2(\text{TPM} + 1)$ across reference tissue or cell samples.

### Multi-Dimensional Stratified Matching

Let $Q = \{g_1, g_2, \dots, g_k\}$ represent the user's query gene list of size $k$. The background genome $B$ is partitioned into multi-dimensional bins:

$$\text{Bin}(g) = \left( b_{\text{expr}}(g), b_{\text{length}}(g), b_{\text{gc}}(g), b_{\text{biotype}}(g) \right)$$

For each query gene $g \in Q$, the algorithm samples a surrogate gene $g' \in B \setminus Q$ from the identical covariate stratum:

$$g' \sim \text{Uniform}\left(\{ h \in B \mid \text{Bin}(h) = \text{Bin}(g) \}\right)$$

### Balance Assessment

Covariate balance between query and null sets is evaluated using the **Standardized Mean Difference (SMD)**:

$$\text{SMD} = \frac{|\bar{X}_{\text{query}} - \bar{X}_{\text{null}}|}{\sqrt{\frac{s_{\text{query}}^2 + s_{\text{null}}^2}{2}}}$$

An $\text{SMD} < 0.1$ indicates excellent covariate balance between the query signature and the empirical negative control sets. The Kolmogorov-Smirnov two-sample test further assesses whether the overall shape of the empirical cumulative distribution functions (ECDF) matches across the full feature range.

# Frequently Asked Questions

### What is a matched null gene set?
A matched null gene set is a randomly selected group of genes designed to serve as an empirical negative control, where each gene is selected to match the query gene list in specific physical or biological characteristics such as expression level, gene length, GC content, or biotype.

### Why not use simple random permutations for GSEA?
Simple random sampling draws genes uniformly from the entire genome. Because real biological query sets (e.g., differentially expressed genes) are typically biased toward longer or more highly expressed transcripts, uniform random sets create unrealistic null distributions that underestimate false positive rates.

### What is the Gene Matrix Transposed (GMT) format?
GMT is a standard tab-delimited file format used by GSEA, MSigDB, and fgsea. Each row contains the gene set name, an optional description or URL, and a tab-separated list of gene symbols.

### How does bin resolution affect matching?
Bin resolution controls how finely the covariate feature space is partitioned. Tercile (3 bins) provides robust sampling when query sets are small; decile (10 bins) provides tighter covariate matching for large query lists with extensive background gene pools.

### Which model organisms are supported out of the box?
The tool provides built-in reference backgrounds for human (*Homo sapiens*), mouse (*Mus musculus*), rat (*Rattus norvegicus*), zebrafish (*Danio rerio*), fruit fly (*Drosophila melanogaster*), nematode (*Caenorhabditis elegans*), and yeast (*Saccharomyces cerevisiae*).

### Can I upload a custom background gene list?
Yes. You can supply a custom CSV or TSV file containing your study's specific background genes, tissue-specific expression TPM values, and custom feature annotations.

### What is an acceptable Standardized Mean Difference (SMD)?
In biostatistical matching and epidemiology, an $\text{SMD} < 0.10$ is widely accepted as indicating negligible covariate imbalance between groups.

### How are ties and empty bins handled?
If a specific multidimensional bin contains fewer candidate background genes than required, the sampling algorithm gracefully relaxes adjacent bin boundaries while reporting balance metrics.

### Does the tool support sampling with and without replacement?
Yes. Sampling without replacement is recommended for standard negative controls, while sampling with replacement is useful when query sets are large relative to the background pool.

### How do I use the generated GMT files in R fgsea?
You can load the exported GMT file directly using `fgsea::gmtPathways("matched_null_sets.gmt")` and compute empirical enrichment scores alongside your experimental gene sets.

### How are gene identifiers converted?
The tool natively accepts both official gene symbols (e.g., *TP53*, *BRCA1*) and Ensembl Gene Identifiers (e.g., *ENSG00000141510*), allowing you to output your preferred format.

### Is the random generation reproducible?
Yes. Providing an integer seed (e.g., `seed = 42`) guarantees exact reproducibility across runs, scripts, and collaborators.

# Web Application

For researchers who prefer an interactive visual interface without writing code, a full web application is hosted at:

Web Application:
https://www.pepkio.com/tools/matched-null-gene-set-generator

The web version provides an interactive interface, shareable links, protocol generation, printable worksheets, and visualization tools. It allows researchers to upload gene lists, adjust matching parameters interactively, visualize balance histograms and ECDF plots, and export GMT/CSV files with a single click.

# Related Resources

- GitHub Repository: https://github.com/pepkio/pepkio-matched-null-gene-set-generator
- PyPI Package: https://pypi.org/project/pepkio-matched-null-gene-set-generator/
- Web Application: https://www.pepkio.com/tools/matched-null-gene-set-generator

# About Pepkio

Pepkio (https://www.pepkio.com/) develops software tools and bioinformatics solutions for life science researchers, including laboratory calculators and analysis services (https://www.pepkio.com/cro). Our bioinformatics platform supports transcriptomic analysis, single-cell RNA-seq processing, and functional genomics workflows.

# Citation

If you use the Pepkio Matched Null Gene Set Generator in published research, please cite:

```bibtex
@software{pepkio_matched_null_gene_set_generator,
  author = {{Pepkio Open Science}},
  title = {Pepkio Matched Null Gene Set Generator: Empirical Confound-Matched Negative Controls for Gene Set Enrichment Analysis},
  url = {https://www.pepkio.com/tools/matched-null-gene-set-generator},
  year = {2026}
}
```

# License

Distributed under the MIT License. See `LICENSE` for details.

# Keywords

matched null gene set generator, gene set enrichment analysis negative control, GSEA confounder correction, fgsea matched background, clusterProfiler negative control, gene length bias correction, RNA-seq expression matching, empirical null gene sets, pathway enrichment calibration, gene set permutation test, Standardized Mean Difference gene matching, Kolmogorov-Smirnov gene set balance, GMT file generator, biological negative control generator, transcript length confounder, GC content bias enrichment, functional genomics null model, differential expression bias correction, human gene set matcher, mouse gene set null generator, zebrafish matched gene sets, yeast pathway null control, custom background gene enrichment, stratified gene sampling, bioinformatics gene list randomizer, over-representation analysis control, camera pathway test calibration, topGO length bias, gseapy matched control, single-cell marker gene null set, CRISPR hit validation controls, gene ontology false discovery control, multi-dimensional covariate binning, transcriptomics empirical FDR, bioinformatic negative control, reproducible gene set analysis, gene set balance metrics, Ensembl ID matcher, gene symbol null generator, life science statistical tools
