from Bio import SeqIO

fasta_file = "../data/ls_orchid.fasta"

records = list(SeqIO.parse(fasta_file, "fasta"))

print("=" * 50)
print("FASTA ANALYZER")
print("=" * 50)

print(f"Total sequences : {len(records)}")

a=1

lengths = []

for record in records:
	print("=" * 50)
	print(f"\nSequence No.: {a}")
	a += 1
	print(f"Sequence ID : {record.id}")
	print(f"Description : {record.description}")

	sequence = str(record.seq)

	length = len(sequence)

	lengths.append(length)

	print(f"Length : {length}")

	A = sequence.count("A")
	T = sequence.count("T")
	G = sequence.count("G")
	C = sequence.count("C")

	print("\nBase Counts")
	print(f"A : {A}")
	print(f"T : {T}")
	print(f"G : {G}")
	print(f"C : {C}")

	gc = ((G + C) / length) * 100
	at = ((A + T) / length) * 100

	print(f"\nGC Content : {gc:.2f}%")
	print(f"AT Content : {at:.2f}%")

longest_record = records[0]
shortest_record = records[0]

for record in records:

    if len(record.seq) > len(longest_record.seq):
        longest_record = record

    if len(record.seq) < len(shortest_record.seq):
        shortest_record = record

print("=" * 50)

print("Longest Sequence")
print("ID :", longest_record.id)
print("Description :", longest_record.description)
print("Length :", len(longest_record.seq))

print()

print("Shortest Sequence")
print("ID :", shortest_record.id)
print("Description :", shortest_record.description)
print("Length :", len(shortest_record.seq))

print()

average = sum(lengths)/len(lengths)
print(f"Average Length :", round(average,2))
