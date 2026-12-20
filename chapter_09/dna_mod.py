def dna_analyser(sequence, dic_1, dic_2):
    """
    Cleans the input string with .upper() and .strip(),
    Uses a for loop to check every base in the sequence,
    while simultaneously creating a two strings,
    and printing them after along with the original string
    """
    original_strand = ""
    complementary_strand = ""
    mrna_strand = ""
    sequence = sequence.strip()
    sequence = sequence.upper()
    for letter in sequence:
        if letter not in dic_1.keys():
            print("Error try again")
            return
        else:
            original_strand += f"{letter}"
    for letter in original_strand:
        complementary_strand += f"{dic_1[letter]}"
        mrna_strand += f"{dic_2[letter]}"
    print(f"Original strand: {original_strand}\nComplementary strand: {complementary_strand}\nmRNA strand: {mrna_strand}")
