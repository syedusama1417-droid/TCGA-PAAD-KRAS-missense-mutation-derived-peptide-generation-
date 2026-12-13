import pandas as pd
import re
import argparse
from pathlib import path


parser = argparse.ArgumentParser(
    description="Generate mutant and wild-type KRAS peptides."
)

parser.add_argument("--mutations", required=True,
                    help="Path to TCGA mutation file")

parser.add_argument("--fasta", required=True,
                    help="Path to KRAS reference FASTA")

parser.add_argument("--output", required=True,
                    help="Output TSV file")

args = parser.parse_args()

mutation_file = Path(args.mutations)
fasta_file = Path(args.fasta)
output_file = Path(args.output)

output_file.parent.mkdir(parents=True, exist_ok=True)


with open(fasta_file) as f:
    sequence = "".join(line.strip() for line in f if not line.startswith(">"))

print("KRAS reference length:", len(sequence))
print("KRAS N-terminus:", sequence[:30])

df = pd.read_csv(mutation_file, sep="\t", comment="#", low_memory=False)
kras = df[
    (df["Hugo_Symbol"] == "KRAS") &
    (df["Variant_Classification"] == "Missense_Mutation")
].copy()

records = []
for _, row in kras.iterrows():
    hgvsp = str(row["HGVSp_Short"])
    match = re.fullmatch(r"p\.([A-Z])(\d+)([A-Z])", hgvsp)
    if not match:
        continue

    wt_aa = match.group(1)
    position = int(match.group(2))
    mut_aa = match.group(3)

    if position < 1 or position > len(sequence):
        continue

    reference_from_fasta = sequence[position - 1]
    if reference_from_fasta != wt_aa:
        print(
            "WARNING:", hgvsp, "expects", wt_aa,
            "but FASTA has", reference_from_fasta
        )
        continue

    records.append({
        "HGVSc": row["HGVSc"],
        "HGVSp": row["HGVSp"],
        "HGVSp_Short": hgvsp,
        "Protein_Position": position,
        "WT_AA": wt_aa,
        "Mutant_AA": mut_aa,
        "Patient_ID": str(row["Tumor_Sample_Barcode"])[:12],
        "Tumor_Sample_Barcode": row["Tumor_Sample_Barcode"]
    })

mutations = pd.DataFrame(records).drop_duplicates()
print("\nUnique patient-level missense mutations:", len(mutations))
print("Unique protein changes:", mutations["HGVSp_Short"].nunique())

peptides = []
for _, row in mutations.iterrows():
    position = int(row["Protein_Position"])
    wt_sequence = sequence
    mutant_sequence = (
        sequence[:position - 1] +
        row["Mutant_AA"] +
        sequence[position:]
    )

    for length in range(8, 12):
        for start in range(
            max(1, position - length + 1),
            min(position, len(sequence) - length + 1) + 1
        ):
            end = start + length - 1
            wt_peptide = wt_sequence[start - 1:end]
            mutant_peptide = mutant_sequence[start - 1:end]
            mutant_index = position - start

            if (
                0 <= mutant_index < length and
                wt_peptide[mutant_index] != mutant_peptide[mutant_index]
            ):
                peptides.append({
                    "Patient_ID": row["Patient_ID"],
                    "Tumor_Sample_Barcode": row["Tumor_Sample_Barcode"],
                    "HGVSc": row["HGVSc"],
                    "HGVSp": row["HGVSp"],
                    "HGVSp_Short": row["HGVSp_Short"],
                    "Protein_Position": position,
                    "WT_AA": row["WT_AA"],
                    "Mutant_AA": row["Mutant_AA"],
                    "Peptide_Length": length,
                    "Window_Start": start,
                    "Window_End": end,
                    "WT_Peptide": wt_peptide,
                    "Mutant_Peptide": mutant_peptide
                })

peptides = pd.DataFrame(peptides).drop_duplicates()
peptides.to_csv(output_file, sep="\t", index=False)

print("\nTotal peptide pairs generated:", len(peptides))
print("\nProtein variants:")
print(mutations["HGVSp_Short"].value_counts().to_string())
print("\nExample peptide pairs:")
print(
    peptides[
        ["HGVSp_Short", "Peptide_Length", "WT_Peptide", "Mutant_Peptide"]
    ].head(20).to_string(index=False)
)
print("\nSaved to:", output_file)
