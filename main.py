from parser_validator import parser_validator
from complementary_string_generator import complementary_string_generator
from orf_finder_translator import orf_finder
from weight_calculator import calculate_protein_weights
from filter_annotator import filter_proteins
from report_generator import report_generator

fasta_list=[]
while True:
    line=input()
    if not line:
        break
    fasta_list.append(line)
fasta="\n".join(fasta_list)

dna=parser_validator(fasta)
if dna==None:
    print("Invalid FASTA input.")
else:
    complementary=complementary_string_generator(dna["sequence"])
    orf=orf_finder(complementary)
    weight=calculate_protein_weights(orf)
    filter_protein=filter_proteins(weight)
    report=report_generator(filter_protein)
    
    if not report:
        print("No valid proteins found.")
    else:
        print(report)
        