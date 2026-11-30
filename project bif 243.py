def find_pattern(self, pattern):
        positions = []
        clean_pattern = pattern.strip().upper()
        size = len(clean_pattern)
        if size == 0 or size > len(self.bases):
            return positions
        for start in range(len(self.bases) - size + 1):
            if self.bases[start:start + size] == clean_pattern:
                positions.append(start)
        return positions

    def reverse_complement(self):
        pairs = {"A": "T", "T": "A", "C": "G", "G": "C"}
        result = ""
        for base in reversed(self.bases):
            if base in pairs:
                result = result + pairs[base]
        return result


    def search_pattern(self, pattern, seq_id=""):
        clean_pattern, error = check_dna(pattern)
        if error != "":
            return False, "Pattern: " + error, {}
        if seq_id.strip() == "":
            targets = self.list_sequences()
            if len(targets) == 0:
                return False, "There are no sequences to search.", {}
        else:
            sequence = self.find(seq_id)
            if sequence is None:
                return False, f"Unknown sequence ID: {seq_id.strip().upper()}.", {}
            targets = [sequence]
        matches = {}
        for sequence in targets:
            positions = sequence.find_pattern(clean_pattern)
            if len(positions) > 0:
                matches[sequence.seq_id] = positions
        return True, f"Searched {len(targets)} sequence(s) for {clean_pattern}.", matches

    def reverse_complement_of(self, seq_id):
        sequence = self.find(seq_id)
        if sequence is None:
            return False, f"Unknown sequence ID: {seq_id.strip().upper()}.", ""
        return True, f"Reverse complement of {sequence.seq_id}.", sequence.reverse_complement()

    def save_to_file(self, filename):
        try:
            file = open(filename, "w")
            count = 0
            for sequence in self.list_sequences():
                file.write(sequence.seq_id + ":" + sequence.bases + "\n")
                count = count + 1
            file.close()
        except OSError:
            return False, f"Could not write to {filename}."
        return True, f"Saved {count} sequence(s) to {filename}."

    def load_from_file(self, filename):
        try:
            file = open(filename, "r")
        except OSError:
            return False, f"File {filename} was not found. Nothing was loaded."

        lines = file.readlines()
        file.close()

        loaded = {}
        for line in lines:
            clean = line.strip()
            if clean != "":
                parts = clean.split(":")
                if len(parts) != 2:
                    return False, "File format is wrong. Nothing was loaded."
                seq_id = parts[0].strip().upper()
                text = parts[1].strip()
                bases, error = check_dna(text)
                if seq_id == "" or error != "":
                    fallback_id = seq_id if seq_id != "" else "?"
                    return False, f"Record {fallback_id} has invalid values. Nothing was loaded."
                if seq_id in self.sequences or seq_id in loaded:
                    return False, f"Duplicate ID {seq_id}. Nothing was loaded."
                loaded[seq_id] = DNASequence(seq_id, bases)

        for key in loaded:
            self.sequences[key] = loaded[key]
        return True, f"Loaded {len(loaded)} sequence(s) from {filename}."


def pattern_menu(collection):
    print("--- Find a pattern ---")
    while True:
        pattern = read_text("Pattern to find (A, C, G, T): ")
        seq_id = read_text("Sequence ID (press Enter to search all): ")
        ok, message, matches = collection.search_pattern(pattern, seq_id)
        if ok:
            break
        print("Rejected: " + message)
        if not ask_retry():
            return
    print(message)
    if len(matches) == 0:
        print("Pattern not found.")
    for match_id in sorted(matches):
        positions = matches[match_id]
        parts = []
        for p in positions:
            parts.append(str(p))
        text = ", ".join(parts)
        print(f"{match_id}: {len(positions)} match(es) at position(s) {text}")


def revcomp_menu(collection):
    print("--- Reverse complement ---")
    if len(collection.sequences) == 0:
        print("No sequences stored yet.")
        return
    show_sequence_list(collection)
    while True:
        seq_id = read_text("Sequence ID: ")
        ok, message, result = collection.reverse_complement_of(seq_id)
        if ok:
            original = collection.find(seq_id).bases
            print(message)
            print(f"Original:           {original}")
            print(f"Reverse complement: {result}")
            return
        print("Rejected: " + message)
        if not ask_retry():
            return


def save_menu(collection):
    ok, message = collection.save_to_file(DATA_FILE)
    if ok:
        print(message)
    else:
        print("Rejected: " + message)


def load_menu(collection):
    ok, message = collection.load_from_file(DATA_FILE)
    if ok:
        print(message)
    else:
        print("Could not load: " + message)
