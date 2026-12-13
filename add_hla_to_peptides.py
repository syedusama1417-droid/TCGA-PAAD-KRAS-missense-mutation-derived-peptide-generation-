
from pathlib import Path
import pandas as pd

# Locate repository directory
BASE_DIR = Path(__file__).resolve().parent

# Input and output directories
DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

# Input files
peptide_file = PROCESSED_DIR / "KRAS_mutant_WT_peptides.tsv"
hla_file = PROCESSED_DIR / "TCGA_PAAD_HLA_matched.tsv"

# Output file
output_file = PROCESSED_DIR / "KRAS_peptides_with_HLA.tsv"

# Create output directory if it does not exist
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Load datasets
peptides = pd.read_csv(peptide_file, sep="\t", dtype=str)
hla = pd.read_csv(hla_file, sep="\t", dtype=str)

# Retain patient identifiers and HLA class I alleles
hla = hla[
    [
        "patient",
        "HLA-A_1", "HLA-A_2",
        "HLA-B_1", "HLA-B_2",
        "HLA-C_1", "HLA-C_2"
    ]
].copy()

# Rename patient identifier column
hla = hla.rename(columns={"patient": "Patient_ID"})

# Integrate HLA information with peptide records
merged = peptides.merge(hla, on="Patient_ID", how="left")

# Assess HLA availability
has_hla = merged["HLA-A_1"].notna()

print("Total peptide rows:", len(merged))
print("Peptide rows with HLA:", has_hla.sum())
print("Peptide rows without HLA:", (~has_hla).sum())

# Display example records
print("\nExample merged rows:")
print(
    merged[
        [
            "Patient_ID", "HGVSp_Short", "Peptide_Length",
            "WT_Peptide", "Mutant_Peptide",
            "HLA-A_1", "HLA-A_2",
            "HLA-B_1", "HLA-B_2",
            "HLA-C_1", "HLA-C_2"
        ]
    ].head(10).to_string(index=False)
)

# Export integrated dataset
merged.to_csv(output_file, sep="\t", index=False)

print("\nSaved to:", output_file)

