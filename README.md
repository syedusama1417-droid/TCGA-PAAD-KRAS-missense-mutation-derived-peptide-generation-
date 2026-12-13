
# TCGA-PAAD KRAS Missense Mutation-Derived Peptide Generation

## Overview

This repository contains a Python-based workflow for identifying KRAS missense mutations in the TCGA Pancreatic Adenocarcinoma (TCGA-PAAD) dataset and generating corresponding mutant and wild-type (WT) peptide sequences.

The workflow verifies reported amino-acid substitutions against the UniProt KRAS reference protein (P01116) and generates overlapping mutation-containing peptides of 8, 9, 10, and 11 amino acids.

This work forms part of the computational neoantigen research workflow under the HDMCN project.

## Research Objective

To generate candidate KRAS mutation-derived peptide sequences from TCGA-PAAD missense mutation records and retain their corresponding wild-type peptide sequences for downstream comparative analysis and neoantigen prioritization.

## Repository Contents

```text
.
├── generate_kras_peptides.py
└── README.md
```

## Dataset and Reference Sequence

### Mutation Dataset

- Source: TCGA-PAAD mutation annotation data
- File: `data_mutations.txt`
- Genome reference: GRCh37
- The analysis filters records classified as `Missense_Mutation` for the `KRAS` gene.

### Reference Protein

- Protein: KRAS
- UniProt accession: P01116
- Reference sequence length: 189 amino acids
- Local reference file: `KRAS_P01116.fasta`

## Methodology

The peptide-generation workflow consists of the following steps:

1. Load the KRAS reference protein sequence from the FASTA file.
2. Read the TCGA-PAAD mutation annotation table.
3. Filter records for KRAS missense mutations.
4. Parse protein-level HGVS annotations, such as `p.G12D`.
5. Verify the reported reference amino acid against the corresponding residue in the UniProt P01116 sequence.
6. Exclude records that cannot be parsed or whose reference residue does not match.
7. Construct the mutant KRAS protein sequence by substituting the alternate amino acid.
8. Generate overlapping 8-, 9-, 10-, and 11-amino-acid peptide windows containing the mutation.
9. Extract the corresponding WT peptide from the same reference-protein window.
10. Export paired WT and mutant peptide sequences into a tab-separated output file.

## Software Requirements

- Python 3.10 or compatible version
- pandas
- Python standard library: `re`

Install pandas if it is not already installed:

```bash
pip install pandas
```

## Execution

Ensure that the input file paths in `generate_kras_peptides.py` point to the correct locations on your system.

Run:

```bash
python generate_kras_peptides.py
```

The script generates:

```text
KRAS_mutant_WT_peptides.tsv
```

## Output Description

The output table contains information including:

| Column | Description |
|---|---|
| Patient_ID | 12-character TCGA patient identifier |
| Tumor_Sample_Barcode | TCGA tumor sample identifier |
| HGVSc | Coding DNA HGVS annotation |
| HGVSp | Protein HGVS annotation |
| HGVSp_Short | Short protein substitution annotation |
| Protein_Position | Amino-acid position of the mutation |
| WT_AA | Reference amino acid |
| Mutant_AA | Alternate amino acid |
| Peptide_Length | Peptide length (8–11 amino acids) |
| Window_Start | Peptide start position |
| Window_End | Inclusive peptide end position |
| WT_Peptide | Wild-type peptide sequence |
| Mutant_Peptide | Mutation-containing peptide sequence |

## Reported Results

In the documented analysis:

- 119 patient-level KRAS missense mutation records were retained.
- Nine distinct KRAS protein substitutions were identified.
- 4,522 paired WT and mutant peptide records were generated.

The 4,522 records include repeated peptide sequences occurring in different patient records; they do not represent 4,522 unique peptide sequences.

These values describe the documented analysis and should be independently reproduced when running the workflow on the same input files.

## Scope and Limitations

This script performs mutation verification, mutant protein sequence construction, and candidate peptide generation.

It does not independently establish:

- HLA-binding affinity.
- Natural antigen processing or presentation.
- Peptide immunogenicity.
- T-cell recognition or activation.
- Experimental validation of neoantigen candidates.

These analyses require additional computational or experimental workflows.

## Reproducibility

For reproducibility:

- Preserve the original TCGA mutation dataset and its download metadata.
- Preserve the UniProt reference FASTA and accession information.
- Record the Python and pandas versions.
- Use the same mutation annotation and reference sequence versions when comparing results.
- Keep generated data files separate from source code where practical.

## Project Context

This repository documents the KRAS mutation-derived peptide-generation component of the HDMCN computational neoantigen research project in pancreatic ductal adenocarcinoma (PDAC).

