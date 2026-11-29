def save_sequences(collection, filename):
    f = open(filename, "w")
    for key in collection.sequences:
        seq = collection.sequences[key]
        f.write(seq.seq_id + "," + seq.bases + "\n")
    f.close()


def load_sequences(collection, filename):
    f = open(filename, "r")
    lines = f.readlines()
    f.close()
    for line in lines:
        line = line.strip()
        if line != "":
            parts = line.split(",")
            seq_id = parts[0]
            bases = parts[1]
            collection.sequences[seq_id] = DNASequence(seq_id, bases)
