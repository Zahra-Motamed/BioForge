
AMINO_ACID_WEIGHTS = {
    'A': 89.09, 'R': 174.20, 'N': 132.12, 'D': 133.10,
    'C': 121.16, 'E': 147.13, 'Q': 146.15, 'G': 75.07,
    'H': 155.16, 'I': 131.17, 'L': 131.17, 'K': 146.19,
    'M': 149.21, 'F': 165.19, 'P': 115.13, 'S': 105.09,
    'T': 119.12, 'W': 204.23, 'Y': 181.19, 'V': 117.15
}


def calculate_protein_weights(proteins):
    weighted_proteins = []

    for protein in proteins:
        sequence = protein["sequence"]

        length = len(sequence)

        total_weight = 0

        for amino_acid in sequence:
            total_weight += AMINO_ACID_WEIGHTS[amino_acid]

        molecular_weight = total_weight - 18.015 * (length - 1)

        new_protein = protein.copy()

        new_protein["length"] = length
        new_protein["mw"] = round(molecular_weight, 3)

        weighted_proteins.append(new_protein)

    return weighted_proteins
