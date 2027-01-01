import copy

def report_generator(filter_list):
    proteins=copy.deepcopy(filter_list)

    if not filter_list:
        return "No valid proteins found." 
    else:
        sorted_protein=[]
        while len(proteins)>0:
            max_index=0
            for i in range(1,len(proteins)):
                if proteins[i]["mw"]>proteins[max_index]["mw"]:
                    max_index=i
            sorted_protein.append(proteins.pop(max_index))
            
        report_list=[]    
        title="======= BioForge Analysis Report ======="+"\n"+"ID | Length | MW (kDa) | Strand"
        report_list.append(title)
        
        for i in range(len(sorted_protein)):
            pro_data= sorted_protein[i]["protein_id"]+" | "+str(sorted_protein[i]["length"])+" | "+str(round((sorted_protein[i]["mw"]/1000),2))+" | "+sorted_protein[i]["strand"]
            report_list.append(pro_data)
            
        report="\n".join(report_list)
        return report
        