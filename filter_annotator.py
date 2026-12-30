from math import isfinite
from typing import Any, Dict, List


MIN_MW_DA = 500.0
MAX_MW_DA = 200000.0


def _to_finite_number(value: Any, field_name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{field_name} must be a number.")

    try:
        number = float(value)
    except OverflowError as error:
        raise ValueError(f"{field_name} is too large.") from error

    if not isfinite(number):
        raise ValueError(f"{field_name} must be a finite number.")

    return number


def filter_and_annotate(
    proteins: List[Dict[str, Any]],
    min_mw_da: float = MIN_MW_DA,
    max_mw_da: float = MAX_MW_DA,
) -> List[Dict[str, Any]]:
    if not isinstance(proteins, list):
        raise TypeError("Proteins must be provided as a list.")

    min_mw_da = _to_finite_number(min_mw_da, "min_mw_da")
    max_mw_da = _to_finite_number(max_mw_da, "max_mw_da")

    if min_mw_da < 0 or max_mw_da < 0:
        raise ValueError("Molecular-weight limits cannot be negative.")

    if min_mw_da > max_mw_da:
        raise ValueError(
            "Minimum molecular weight cannot exceed maximum."
        )

    accepted_proteins = []

    for index, protein in enumerate(proteins, start=1):
        if not isinstance(protein, dict):
            raise TypeError(
                f"Protein number {index} must be a dictionary."
            )

        if "mw" not in protein:
            raise ValueError(
                f"Protein number {index} has no 'mw' field."
            )

        molecular_weight = _to_finite_number(
            protein["mw"],
            f"mw of protein number {index}",
        )

        if min_mw_da <= molecular_weight <= max_mw_da:
            annotated_protein = protein.copy()
            protein_number = len(accepted_proteins) + 1
            annotated_protein["protein_id"] = (
                f"BFG_{protein_number:03d}"
            )
            accepted_proteins.append(annotated_protein)

    return accepted_proteins