from Bio import SeqIO

fasta_file = "../data/sample.fasta"

records = list(SeqIO.parse(fasta_file,"fasta"))

for record in records:
	print("=" * 50)
	print(f"ID  : {record.id}")
	print(f"Sequence : {record.seq}")
	print(f"Length : {len(record.seq)}")
	sequence = str(record.seq)
	print(f"Reverse : {sequence[::-1]}")


	bases = {
		"A": "T",
		"T": "A",
		"G": "C",
		"C": "G"
	}

	complement = ""
	for base in sequence:
		complement += bases[base]

	print(f"Complement : {complement}")
	print(f"Reverse Complement : {complement[::-1]}")
	print(f"A : {sequence.count("A")}")
	print(f"T : {sequence.count("T")}")
	print(f"G : {sequence.count("G")}")
	print(f"C : {sequence.count("C")}")
	gc = ((sequence.count("G") + sequence.count("C")) / (sequence.count("A") + sequence.count("T") + sequence.count("G") + sequence.count("C"))) * 100
	print(f"GC% : {gc:.2f}%")
