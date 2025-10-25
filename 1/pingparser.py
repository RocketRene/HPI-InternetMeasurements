from fileinput import filename
import re
import numpy as np
from argparse import ArgumentParser
import seaborn as sns
import matplotlib.pyplot as plt

description = "Parse ping logs, calculate RTT statistics, and generate latency visualizations (histogram, CDF, time-series plots)."
parser = ArgumentParser(prog="Ping Output Analyser", description=description)


parser.add_argument("-f", "--filename")

args = parser.parse_args()
if args.filename != None:
    filename = args.filename
    print(filename)
else:
    print("No filename Provided, using ./ping-oneweb-gw-241206-001205.txt")
    filename = "ping-oneweb-gw-241206-001205.txt"

with open(filename, "r") as file:
    file_in_memory = file.read()

times = []
for line in file_in_memory.splitlines():
    match = re.search(r"time=([\d.]+)\s*ms", line)
    if match:
        time_ms = float(match.group(1))
        times.append(time_ms)


print(f"there are {len(times)} measurements in the file")

np_times = np.array(times)
print("Round Trip Time Statistics")
print(f"Min {np_times.min()} ms")
print(f"Max {np_times.max()} ms")
print(f"Average {np_times.mean()} ms")
print(f"Median {np.percentile(np_times, 50)} ms")


histogram = sns.histplot(np_times)
plt.savefig("ping-histogram.png")
plt.show()
