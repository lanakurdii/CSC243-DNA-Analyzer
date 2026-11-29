# -*- coding: utf-8 -*-
"""
Created on Sun Nov 29 19:16:48 2026

@author: dell
"""
class DNASequence:
    def __init__(self, seq_id, bases):
        self.seq_id = seq_id
        self.bases = bases

    def base_counts(self):
        pass

    def gc_percent(self):
        pass

    def to_dict(self):
        pass


class SequenceCollection:
    def __init__(self):
        self.sequences = {}

    def add_sequence(self, seq_id, text):
        pass

    def statistics(self, seq_id):
        pass

    def summary(self):
        pass


def add_sequence_menu(collection):
    pass


def stats_menu(collection):
    pass
