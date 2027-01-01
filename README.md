# BRCA 1 Gene Sequence Analyser
*  A pure python bioinformatics tool(brca1_analyser.py) is designed to parse raw FASTA files and perform foundational molecular biology sequence analysis , from nucleotide composition and calculating the length of the DNA sequence, molecular weight calculation, transcription ,Open Reading Frame (ORF) detection ,translation.
* BRCA1 gene( sequence_fasta ) : is extracted from NCBI.
* FASTA file parser: it reads the standard FASTA files ,separates the header line(starting with >), removes whitespaces,converts them to uppercase and extracts clean nucleotide sequence.
* The nucleotide sequence and length : calculates the total number of bases in the sequence, along with the molecular weight of the DNA sequence returning the value in g/mol.
* Calculates the amount of AT content and GC content: it calculates the amount of AT and GC content and returns its value in percentage(%).
* Central Dogma Pipeline:
 * Transcription: Converts the DNA sequence to RNA sequence while replacing Thymine with Uracil.
 * Open Reading Frame(ORF): it scans the mRNA sequence to locate the initiation codon(AUG),and terminates when it reaches any of the stop codons(UAA,UAG,UGA).
 * Translation: It translates the mRNA codons to their respective single letter amino acids sequence based on the ORF.
## Files in this repository :
  * brca1_analyser.py : contains the main python script containing FASTA parsing, core sequence analysis algorithms.
  * sequence_fasta : contains the BRCA1 gene extracted from NCBI.
  * README.md : Project documentation.
## Sample Output:
* The DNA sequence is GCTGAGACTTCCTGGACGGGGGACAGGCTGTGGGGTTTCTCAGATAACTGGGCCCCTGCGCTCAGGAGGCCTTCACCCTCTGCTCTGGGTAAAGTTCATTGGAA...[truncated]
* Length of dna sequence: 7088 bases
* The molecular weight of DNA sequence is:  2196509.38 g/mol
* The amount of GC content in the sequence is: 41.77 %
* The amount of AT content in the sequence is: 58.23 %
* The RNA sequence is: GCUGAGACUUCCUGGACGGGGGACAGGCUGUGGGGUUUCUCAGAUAACUGGGCCCCUGCGCUCAGGAGGCCUUCACCCUCUGCUCUGGGUAAAGUUCAUUGGAAC...[truncated]
* The amino acid sequence is :  MDLSALRVEEVQNVINAMQKILECPICLELIKEPVSTKCDHIFCKFCMLKLLNQKKGPSQCPLCKNDITKRSLQESTRFSQLVEELLKIICAFQLDTGLEYANSYN...[truncated]
