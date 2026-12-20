import glob
import os

# First-to-Pass Even-Square Sum: read the single input file, sum the
# squares of the even integers (exact Python integers, so values with
# up to 1000 digits are handled, negatives and zero included), and
# write the answer as one decimal line in the matching output file.
source, = glob.glob("/input/*")
data = open(source, "rb").read().split()
total = 0
for token in data:
    # Parity is decided by the last digit; skip odd tokens without
    # converting them, which keeps huge odd integers cheap.
    if token[-1:] in b"02468":
        value = int(token)
        total += value * value
os.makedirs("/output", exist_ok=True)
name = os.path.basename(source)
stem = name[:-3] if name.endswith(".in") else name
with open("/output/" + stem + ".out", "w") as out:
    out.write(str(total) + "\n")
