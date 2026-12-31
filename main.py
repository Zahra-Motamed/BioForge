from parser_validator import parser_validator
from complementary_string_generator import complementary_string_generator

fasta=[]

while True:
    line=input()
    if not line:
        break
    fasta.append(line)

dna=parser_validator(fasta)
if dna==None:
    print("Invalid FASTA input.")
else:
    complementary=complementary_string_generator(dna)