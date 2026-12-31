
def complementary_string_generator(dna):
    replacements={"A":"T","T":"A","C":"G","G":"C"}
    complement=""
    forward_reverse={}
    for char in dna["sequence"]:
        for old,new in replacements.items():
            if char==old:
                complement+=new

    reverse_complement=complement[::-1]
    forward_reverse["forward"]=dna["sequence"]
    forward_reverse["reverse_complement"]=reverse_complement
    
    return forward_reverse