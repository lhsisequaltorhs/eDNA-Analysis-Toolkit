def validate_sequence(seq):
    valid_bases = {'A','T','G','C'}
    for base in seq:
        if base not in valid_bases:
            return False
            
        return True

def count_nucleotides(seq):
    counts = {
        'A' : seq.count('A'),
        'T' : seq.count('T'),
        'G' : seq.count('G'),
        'C' : seq.count('C')
    }
    return counts

def calculate_gc_content(seq):
    g = seq.count('G')
    c = seq.count('C')
    return ((g + c) / len(seq))*100

def calculate_similarity(seq1, seq2):
    length = min(len(seq1), len(seq2))
    matches = 0

    for i in range(length):
        if seq1[i] == seq2[i]:
            matches += 1
            
    similarity = (matches / length)*100
    return similarity

# Main Program

seq1 = input("Enter first DNA sequence: ").upper()
seq2 = input("Enter second DNA sequence: ").upper()

if validate_sequence(seq1) and validate_sequence(seq2):
    print("\nNucleotide Count in sequence 1:", count_nucleotides(seq1))
    print("\nNucleotide Count in sequence 2:", count_nucleotides(seq2))
    print("\nGC Content in sequence 1: {:.2f}%".format(calculate_gc_content(seq1)))
    print("\nGC Content in sequence 2: {:.2f}%".format(calculate_gc_content(seq2)))
    print("\nSimilarity: {:.2f}%".format(calculate_similarity(seq1, seq2)))
else:
    print("\nInvalid DNA sequence entered!")
