def read_fastafile(sequence_fasta):
  dna_seq=""
  dna_header=""
  with open(sequence_fasta,"r")as file:
    for line in file:
      line=line.upper().strip()
      if line.startswith(">"):
       dna_header+=line
      else:
        dna_seq+=line   
    return dna_header,dna_seq
def transcription(dna_seq):
    rna_seq=""
    ad=cyt=thy=gu=uk=gc_content=at_content=0
    for nucleotide in dna_seq:
        if nucleotide=="A":
           ad+=1
           rna_seq+="A"
        elif nucleotide=="G":
           gu+=1
           rna_seq+="G"
        elif nucleotide=="T":
           thy+=1
           rna_seq+="U"
        elif nucleotide=="C":
           cyt+=1
           rna_seq+="C"
        else:
           uk+=1
           rna_seq+="X"
    mw_dna=(ad*313.21)+(gu*329.21)+(thy*304.20)+(cyt*289.19)+17.01
    gc_content=((gu+cyt)/(ad+thy+uk+cyt+gu))*100
    at_content=((ad+thy)/(ad+thy+uk+cyt+gu))*100
    return mw_dna,rna_seq,gc_content,at_content   
def translation(rna_seq):
    amino_acids=""
    codon_table ={
      "UUU": "F", "UUC": "F", "UUA": "L", "UUG": "L",
      "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L",
      "AUU": "I", "AUC": "I", "AUA": "I", "AUG": "M",
      "GUU": "V", "GUC": "V", "GUA": "V", "GUG": "V",
      "UCU": "S", "UCC": "S", "UCA": "S", "UCG": "S",
      "CCU": "P", "CCC": "P", "CCA": "P", "CCG": "P",
      "ACU": "T", "ACC": "T", "ACA": "T", "ACG": "T",
      "GCU": "A", "GCC": "A", "GCA": "A", "GCG": "A",
      "UAU": "Y", "UAC": "Y", "UAA": "*", "UAG": "*",
      "CAU": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
      "AAU": "N", "AAC": "N", "AAA": "K", "AAG": "K",
      "GAU": "D", "GAC": "D", "GAA": "E", "GAG": "E",
      "UGU": "C", "UGC": "C", "UGA": "*", "UGG": "W",
      "CGU": "R", "CGC": "R", "CGA": "R", "CGG": "R",
      "AGU": "S", "AGC": "S", "AGA": "R", "AGG": "R",
      "GGU": "G", "GGC": "G", "GGA": "G", "GGG": "G",
    }
    start_index=rna_seq.find("AUG")
    if start_index!=-1:
       for i in range(start_index,len(rna_seq)-2,3):
          codon=rna_seq[i:i+3]
          if codon=="UAA" or codon=="UAG" or codon=="UGA":
            break 
          amino_acids+=codon_table.get(codon,"X")
    return amino_acids
dna_header,dna_seq=read_fastafile("sequence_fasta")
mw_dna,rna_seq,gc_content,at_content=transcription(dna_seq)
amino_acids=translation(rna_seq)    
print("The DNA sequence is",dna_seq)
print("Length of dna sequence:",len(dna_seq),"base pairs")
print("The molecular weight of DNA sequence is: ",round(mw_dna,2),"g/mol")
print("The amount of GC content in the seqence is:",round(gc_content,2),"%")
print("The amount of AT content in the sequence is:",round(at_content,2),"%")
print("The RNA sequence is:",rna_seq)    
print(" The amino acid sequence is : ",amino_acids)  



    




    
