from dna_mod import dna_analyser
dna_pair = {'A':'T','T':'A','C':'G','G':'C'}
mrna_pair = {'A':'U','T':'A','C':'G','G':'C'}
print(
    "Hello [+_+]\nI am DnA sEqUeNcEr\nI can help convert a "
    "sequence of letters into a DNA sequence while also providing"
    " it's conplementary strand and RNA strand"
    "\nProvided that only letters A,T,C and G are used\n"
    ) 
while True:
    again = input("Press Y if you wish to continue: ")
    again = again.upper()
    if again == 'Y' or again == 'YES':
        sequence = input("Please enter a sequence of letters:\n")
        dna_analyser(sequence, dna_pair, mrna_pair)
    else:
        break
