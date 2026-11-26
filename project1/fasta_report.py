sequences = {}
name = None

with open("data/sequences.fasta") as f:
    for line in f:
        line = line.strip()
        if line.startswith(">"):
            name = line[1:]          
            sequences[name] = ""
        else:
            sequences[name] += line 

print(len(sequences), "sequences loaded")

from seq_functions import gc_content, count_bases

for seq in sequences:
    gc_content = gc_content(seq)
    base_counts = count_bases(seq)
    print(f"{seq}: GC content = {gc_content:.2f}%, Base counts = {base_counts}")