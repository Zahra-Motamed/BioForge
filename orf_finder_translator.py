CODON_MAP = {
    'UUU': 'F', 'UUC': 'F', 'UUA': 'L', 'UUG': 'L',
    'UCU': 'S', 'UCC': 'S', 'UCA': 'S', 'UCG': 'S',
    'UAU': 'Y', 'UAC': 'Y', 'UAA': 'STOP', 'UAG': 'STOP',
    'UGU': 'C', 'UGC': 'C', 'UGA': 'STOP', 'UGG': 'W',
    'CUU': 'L', 'CUC': 'L', 'CUA': 'L', 'CUG': 'L',
    'CCU': 'P', 'CCC': 'P', 'CCA': 'P', 'CCG': 'P',
    'CAU': 'H', 'CAC': 'H', 'CAA': 'Q', 'CAG': 'Q',
    'CGU': 'R', 'CGC': 'R', 'CGA': 'R', 'CGG': 'R',
    'AUU': 'I', 'AUC': 'I', 'AUA': 'I', 'AUG': 'M',
    'ACU': 'T', 'ACC': 'T', 'ACA': 'T', 'ACG': 'T',
    'AAU': 'N', 'AAC': 'N', 'AAA': 'K', 'AAG': 'K',
    'AGU': 'S', 'AGC': 'S', 'AGA': 'R', 'AGG': 'R',
    'GUU': 'V', 'GUC': 'V', 'GUA': 'V', 'GUG': 'V',
    'GCU': 'A', 'GCC': 'A', 'GCA': 'A', 'GCG': 'A',
    'GAU': 'D', 'GAC': 'D', 'GAA': 'E', 'GAG': 'E',
    'GGU': 'G', 'GGC': 'G', 'GGA': 'G', 'GGG': 'G',
}
strands = {"forward":"AGCTATGAAAGCATTTGGGTAGGTC","reverse_complement":"GACCTACCCAAATGCTTTCATAGCT"}
def orf_finder(strands):
    result = []
    for strand_name in ["forward","reverse_complement"]:
        rna = strands[strand_name].replace("T", "U")
        for frame in range(3):
            protein = ""
            start_pos = 0 
            i = frame
            while i + 3 <= len(rna):
                codon = rna[i:i+3]
                amino = CODON_MAP[codon]
                if protein == "":
                    if codon == "AUG":
                        protein = "M"
                        start_pos = i
                elif amino == "STOP":
                    result.append({"sequence" : protein, "strand" : strand_name, "start_pos" : start_pos})
                    protein = ""
                else:
                    protein = protein + amino    
                i = i + 3
    return result

print(orf_finder(strands))