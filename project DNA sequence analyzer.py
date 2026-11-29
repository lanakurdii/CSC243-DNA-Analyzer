# -*- coding: utf-8 -*-
"""
Created on Sun Nov 29 19:16:48 2026

@author: dell
"""
 def read_text(prompt):
    return input(prompt).strip()


def ask_retry():
    answer = input("Try again? (y/n): ").strip().lower()
    return answer == "y" or answer == "yes"


def check_dna(text):
    cleaned = text.strip().upper()
    if cleaned == "":
        return "", "DNA sequence cannot be empty."
    valid_bases = ["A", "C", "G", "T"]
    for ch in cleaned:
        if ch not in valid_bases:
            return "", f"Invalid base '{ch}'. Only A, C, G, T are allowed."
    return cleaned, ""


def show_sequence_list(collection):
    print("Stored sequences:")
    for seq in collection.list_sequences():
        print(f"- {seq.seq_id} ({seq.length()} bases)")


class DNASequence:
    def __init__(self, seq_id, bases):
        self.seq_id = seq_id
        self.bases = bases

    def length(self):
        return len(self.bases)

    def base_counts(self):
        counts = {"A": 0, "C": 0, "G": 0, "T": 0}
        for base in self.bases:
            if base in counts:
                counts[base] = counts[base] + 1
        return counts

    def gc_percent(self):
        if self.length() == 0:
            return 0.0
        counts = self.base_counts()
        gc_total = counts["G"] + counts["C"]
        return 100 * gc_total / self.length()

    def to_dict(self):
        record = {}
        record["seq_id"] = self.seq_id
        record["bases"] = self.bases
        return record


class SequenceCollection:
    def __init__(self):
        self.sequences = {}

    def find(self, seq_id):
        key = seq_id.strip().upper()
        if key in self.sequences:
            return self.sequences[key]
        return None

    def list_sequences(self):
        items = []
        for seq in self.sequences.values():
            items.append(seq)
        return items

    def add_sequence(self, seq_id, text):
        clean_id = seq_id.strip().upper()
        if clean_id == "":
            return False, "Sequence ID cannot be empty."
        if clean_id in self.sequences:
            return False, f"Sequence ID {clean_id} already exists."
        bases, error = check_dna(text)
        if error != "":
            return False, error
        self.sequences[clean_id] = DNASequence(clean_id, bases)
        return True, f"Added sequence {clean_id} ({len(bases)} bases)."

    def statistics(self, seq_id):
        sequence = self.find(seq_id)
        if sequence is None:
            return False, f"Unknown sequence ID: {seq_id.strip().upper()}.", {}
        stats = {
            "length": sequence.length(),
            "counts": sequence.base_counts(),
            "gc_percent": sequence.gc_percent(),
        }
        return True, f"Statistics for {sequence.seq_id}.", stats

    def summary(self):
        result = {
            "count": 0,
            "total_length": 0,
            "average_gc": 0.0,
            "longest_id": None,
            "highest_gc_id": None,
        }
        gc_sum = 0.0
        best_gc = -1.0
        longest = -1
        for sequence in self.list_sequences():
            result["count"] = result["count"] + 1
            seq_len = sequence.length()
            result["total_length"] = result["total_length"] + seq_len
            gc = sequence.gc_percent()
            gc_sum = gc_sum + gc
            if seq_len > longest:
                longest = seq_len
                result["longest_id"] = sequence.seq_id
            if gc > best_gc:
                best_gc = gc
                result["highest_gc_id"] = sequence.seq_id
        if result["count"] > 0:
            result["average_gc"] = gc_sum / result["count"]
        return result


def add_sequence_menu(collection):
    print("--- Add a sequence ---")
    while True:
        seq_id = read_text("Sequence ID: ")
        text = read_text("DNA sequence (A, C, G, T): ")
        ok, message = collection.add_sequence(seq_id, text)
        if ok:
            print(message)
            return
        print("Rejected: " + message)
        if not ask_retry():
            return


def stats_menu(collection):
    print("--- Sequence statistics ---")
    if len(collection.sequences) == 0:
        print("No sequences stored yet.")
        return
    show_sequence_list(collection)
    seq_id = read_text("Sequence ID (press Enter for a summary of all): ")
    if seq_id == "":
        summary_data = collection.summary()
        print(f"Sequences: {summary_data['count']}")
        print(f"Total length: {summary_data['total_length']} bases")
        print(f"Average GC: {summary_data['average_gc']:.2f}%")
        print(f"Longest sequence: {summary_data['longest_id']}")
        print(f"Highest GC%: {summary_data['highest_gc_id']}")
        return
    ok, message, stats = collection.statistics(seq_id)
    if not ok:
        print("Rejected: " + message)
        return
    counts = stats["counts"]
    print(message)
    print(f"Length: {stats['length']}")
    print(f"A: {counts['A']}  C: {counts['C']}  G: {counts['G']}  T: {counts['T']}")
    print(f"GC percentage: {stats['gc_percent']:.2f}%")
