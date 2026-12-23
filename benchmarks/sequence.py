"""Benchmarks on skbio.sequence."""

from skbio import DNA, RNA, Protein


class SequenceRepr:
    param_names = ["sequence_type", "length"]
    params = [["DNA", "RNA", "Protein"], [100, 1_000_000]]

    def setup(self, sequence_type, length):
        cls, pattern = {
            "DNA": (DNA, "ACGTN-.SGT"),
            "RNA": (RNA, "ACGUN-.SGU"),
            "Protein": (Protein, "ACDEX-.WY*"),
        }[sequence_type]
        self.seq = cls((pattern * (length // len(pattern) + 1))[:length])

    def time_repr(self, sequence_type, length):
        repr(self.seq)
