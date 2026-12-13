
# HLA Integration: Execution Report

## 1. Workflow Overview

**Script:** `add_hla_to_peptides.py`  
**Environment:** HDMCN (Conda)  
**Python version:** 3.10  
**Pandas version:** 2.3.3  
**Execution date:** 13 December 2026  
**Execution status:** Successfully executed

## 2. Input Datasets

| Input file | Description |
|---|---|
| `KRAS_mutant_WT_peptides.tsv` | KRAS mutation-derived mutant and corresponding WT peptide records |
| `TCGA_PAAD_HLA_matched.tsv` | Patient-specific HLA class I allele information |

## 3. Processing Methodology

1. Loaded both input datasets using Python and pandas.
2. Selected six HLA class I allele fields: HLA-A_1, HLA-A_2, HLA-B_1, HLA-B_2, HLA-C_1 and HLA-C_2.
3. Standardized the HLA patient identifier column as `Patient_ID`.
4. Integrated HLA information with peptide records using a left join based on `Patient_ID`.
5. Assessed HLA availability using the HLA-A_1 field.
6. Displayed representative integrated peptide records.
7. Exported the merged dataset in TSV format.

## 4. Execution Results

| Parameter | Result |
|---|---:|
| Total peptide records | 4,522 |
| Records with HLA-A_1 available | 4,218 |
| Records without HLA-A_1 | 304 |
| HLA-A_1 availability | 93.28% |
| HLA-A_1 missing | 6.72% |
| Output file generated | Yes |
| Script execution | Successful |

## 5. Output Dataset

**File:** `KRAS_peptides_with_HLA.tsv`

**Location:** `data/processed/`

The output dataset contains patient identifiers, mutation annotations, peptide lengths, corresponding WT and mutant peptide sequences, and six HLA class I allele fields.

## 6. Quality Control and Limitations

- The script completed without execution errors.
- HLA availability was initially assessed using HLA-A_1.
- Missing values across all six HLA allele fields require independent assessment.
- Duplicate patient identifiers in the HLA input dataset require verification.
- HLA integration alone does not establish peptide-HLA binding, natural antigen presentation, or T-cell immunogenicity.

## 7. Reproducibility

Execute the script from the repository root:

```bash
python add_hla_to_peptides.py
```

**Dependency:** pandas >= 2.0

**Final execution status:** HLA integration completed successfully.

