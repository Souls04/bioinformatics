from Bio import SeqIO
fastq_file = "../data/example.fastq"
records = list(SeqIO.parse(fastq_file,"fastq"))

longest = records[0]
shortest = records[0]
highest_average = 0
overall_quality = []
print(f"Total reads : {len(records)}")


for  record  in records:
	print(f"=" * 50)

	print(f"\nID : {record.id}")

	print(f"Sequence Length : {len(record.seq)}")

	avg = (sum(record.letter_annotations["phred_quality"]) / len(record.letter_annotations["phred_quality"]))
	print(f"Average Quality of Sequence : {avg}")

	if len(record.seq) > len(longest.seq):
		longest = record

	if len(record.seq) < len(shortest.seq):
		shortest = record

	if avg > highest_average:
		highest_average = avg
		highest_record = record

	overall_quality.extend(record.letter_annotations["phred_quality"])

print(f"=" * 50)
print(f"\nLongest Sequence ID  : {longest.id}")
print(f"Longest Sequence length : {len(longest.seq)}")
print(f"Longest Sequence : {longest.seq}")

print()

print(f"Shortest Sequence ID : {shortest.id}")
print(f"Shortest Sequence length : {len(shortest.seq)}")
print(f"Shortest Sequence : {shortest.seq}")

print()

print(f"Highest Average Quality : {highest_average}")
print(f"Highest Avg ID : {highest_record.id}")
print(f"Length of sequence : {len(highest_record.seq)}")
print(f"Highest Avg Sequence :{highest_record.seq}")

Average = sum(overall_quality) / len(overall_quality)
print(f"Average overall quality : {Average}")
