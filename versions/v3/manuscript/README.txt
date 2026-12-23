Van Berkel and Bosma's preperiod conjecture for greedy 2-sumfree sequences: a short proof of the FlareZ123 classification for one residue class
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0 or run pdflatex note.tex twice.
The bibliography is included in note.tex.

Run python3 verify.py with standard Python 3 and assertions enabled.
The proof in Section 2 reduces the block identities to n = 0 through 8,
f = 5 through 14 and k = 1 through 15. The program checks all of these
by integer pair enumeration and checks the counts, last membership
mismatch and first gap comparison (a = 1) in Section 3.
The written argument proves the reduction and minimality.
The Lean theorem result excludes preperiod nine for seeds 5 and 21.
https://github.com/the-omega-institute/trureturing/blob/af3c3411b68ec4abe923a3913412b6c384056103/D5/S1/Words/Sumfree/StrictTwoSumfreePreperiodRefutation.lean
