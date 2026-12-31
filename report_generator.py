import copy

def report_generator(filter_list):
    proteins=copy.deepcopy(filter_list)

    if not filter_list:
        return "No valid proteins found." 
    else:
        sorted_protein=[]
        while len(proteins)>0:
            max_protein=proteins[0]
            for item in proteins:
                if item["mw"]>max_protein["mw"]:
                    max_protein=item
            sorted_protein.append(max_protein)
            proteins.remove(item)
            
        report=[]    
        title="======= BioForge Analysis Report ======="+"\n"+"ID | Length | MW (kDa) | Strand"
        report.append(title)
        
        for i in range(len(sorted_protein)):
            pro_data= sorted_protein[i]["protein_id"]+" | "+str(sorted_protein[i]["length"])+" | "+str(round((sorted_protein[i]["mw"]/1000),2))+" | "+sorted_protein[i]["strand"]
            report.append(pro_data)
      
        return report
        