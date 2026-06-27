from Bio import SeqIO
import matplotlib.pyplot as plt

# FASTQ file path
fastq_file = "../data/example.fastq"

# Read all records
records = list(SeqIO.parse(fastq_file, "fastq"))

print(f"Total Reads : {len(records)}")

# -------------------------------
# Average Quality Per Position
# -------------------------------

graph_avg = []

# Number of bases in one read
read_length = len(records[0].seq)

# Outer loop -> Positions
for position in range(read_length):

    temp = []

    # Inner loop -> Reads
    for record in records:

        quality = record.letter_annotations["phred_quality"]

        temp.append(quality[position])

    average = sum(temp) / len(temp)

    graph_avg.append(average)

# -------------------------------
# X-axis
# -------------------------------

positions = range(1, read_length + 1)

# -------------------------------
# Plot
# -------------------------------

plt.figure(figsize=(10,5))

plt.plot(
    positions,
    graph_avg,
    marker="o",
    linewidth=2
)

plt.title("Average Phred Quality per Base Position")

plt.xlabel("Base Position")

plt.ylabel("Average Quality")

plt.grid(True)

plt.tight_layout()

plt.show()
