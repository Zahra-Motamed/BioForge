
def filter_proteins(proteins):
    filtered_proteins = []

    protein_number = 1

    for protein in proteins:

        if (
            protein["length"] >= 4
            and protein["mw"] >= 500
            and protein["mw"] <= 200000
        ):

            new_protein = protein.copy()

            new_protein["protein_id"] = (
                f"BFG_{protein_number:03d}"
            )

            filtered_proteins.append(new_protein)

            protein_number += 1

    return filtered_proteins
