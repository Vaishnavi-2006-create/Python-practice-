dna_seq=input("enter a dna sequence")
dna_seq=dna_seq.upper()
ad=0
thy=0
uk=0
cyt=0
gu=0
rna_seq=""
for nucleotide in dna_seq():
  if nucleotide=="A":
    ad+=1
    rna_seq+=nucleotide
  elif nucleotide=="G":
    gu+=1
    rna_seq=nucleotide
  elif nucleotide=="T":
    thy+=1
    rna_seq="U"
  elif nucleotide=="C":
    cyt+=1
    rna_seq=nucleotide
  else:
    uk+=1
    return "X"
    rna_seq="X"
print("length of dna seqequence:",len(dna_seq))
print("the amount of GC content in the seqence is:",((gu+cyt)/(ad+thy+uk+cyt+gu))*100)
print("the amount of AT content in the seqquence is:",((ad+thy)/(ad+thy+uk+cyt+gu))*100)
print("the RNA sequence is:",rna_seq)



    
