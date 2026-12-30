from typing import Any, Dict, List

from weight import AMINO_ACID_WEIGHTS


WATER_LOSS_DA = 18.015


def protein_molecular_weight(protein_sequence: str) -> float:
    if not isinstance(protein_sequence, str):
        raise TypeError("Protein sequence must be a string.")

    protein_sequence = protein_sequence.strip().upper()

    if not protein_sequence:
        raise ValueError("Protein sequence cannot be empty.")

    invalid_amino_acids = sorted(
        set(protein_sequence) - set(AMINO_ACID_WEIGHTS)
    )

    if invalid_amino_acids:
        invalid_symbols = ", ".join(invalid_amino_acids)
        raise ValueError(f"Unknown amino acid symbol(s): {invalid_symbols}")

    total_free_weight = sum(
        AMINO_ACID_WEIGHTS[amino_acid]
        for amino_acid in protein_sequence
    )

    peptide_bond_count = len(protein_sequence) - 1

    return total_free_weight - peptide_bond_count * WATER_LOSS_DA


def add_length_and_mw(
    orfs: List[Dict[str, Any]]
) -> List[Dict[str, Any]]:
    if not isinstance(orfs, list):
        raise TypeError("ORFs must be provided as a list.")

    weighted_orfs = []

    for index, orf in enumerate(orfs, start=1):
        if not isinstance(orf, dict):
            raise TypeError(f"ORF number {index} must be a dictionary.")

        if "sequence" not in orf:
            raise ValueError(
                f"ORF number {index} has no 'sequence' field."
            )

        protein_sequence = orf["sequence"]

        if not isinstance(protein_sequence, str):
            raise TypeError(
                f"Sequence of ORF number {index} must be a string."
            )

        protein_sequence = protein_sequence.strip().upper()
        molecular_weight = protein_molecular_weight(protein_sequence)

        weighted_orf = orf.copy()
        weighted_orf["sequence"] = protein_sequence
        weighted_orf["length"] = len(protein_sequence)
        weighted_orf["mw"] = molecular_weight

        weighted_orfs.append(weighted_orf)

    return weighted_orfs