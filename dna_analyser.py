dna_seq=input("enter a dna sequence")
dna_seq=dna_seq.upper()
ad=0
thy=0
uk=0
cyt=0
gu=0
rna_seq=""
amino_acids=""
mw=0.0
for nucleotide in dna_seq:
  if nucleotide=="A":
    ad+=1
    rna_seq+=nucleotide
    mw+=313.21
  elif nucleotide=="G":
    gu+=1
    rna_seq+=nucleotide
    mw+=329.21
  elif nucleotide=="T":
    thy+=1
    rna_seq+="U"
    mw+=304.20
  elif nucleotide=="C":
    cyt+=1
    rna_seq+=nucleotide
    mw+=289.18
  else:
    uk+=1
    rna_seq+="X"
codon_table = {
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
print("length of dna seqequence:",len(dna_seq),"bases")
print("The molecular weight of the given sequence is: ",round(mw+18.02,2),"g/mol")
print("The amount of GC content in the sequence is:",round((((gu+cyt)/(ad+thy+uk+cyt+gu))*100),2)
print("The amount of AT content in the sequence is:",round(((ad+thy)/(ad+thy+uk+cyt+gu))*100),2)
print("The RNA sequence is:",rna_seq)
for i in range(0,len(rna_seq)-2,3):
  codon=rna_seq[i:i+3]
  amino_acids+=codon_table.get(codon,"X")
print("The amino acid sequence is",amino_acids)  




    
