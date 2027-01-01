def parser_validator(fastas):
    fasta=fastas.strip().split("\n")
    dna={}
    fasta_str=""   
    if not fasta or not fasta[0].startswith(">") or len(fasta[0].rstrip())<=1:
        return None

    for i in range(1,len(fasta)):
        fasta_str+=str(fasta[i].upper().replace(" ",""))
        
    sequence="".join(char for char in fasta_str if char=="G" or char=="A" or char=="T" or char=="C")

    if not sequence:
        return None
    
    dna["id"] = fasta[0][1:]
    dna["sequence"]=sequence
    return dna  