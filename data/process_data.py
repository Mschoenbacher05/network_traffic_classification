# File: process_data.py
# INCOMPLETE
# -----------------------------------------------------------------------------

# For each packet in the Wireshark capture, calculate the following values
# and append as values to each row.
#
# Values to calculate:
# Average Throughput: Bytes transferred over simulation time
# Instantaneous Throughput: Bytes transferred over a small time differential (eg 1 second)
# Burst Number: Packets from the same source IP over a small time period are clustered into "bursts",
#   assign each burst a unique identifier
# Burst Size: Number of packets in the burst this packet belongs to
# Time Since Last Burst: Current time - last packet time with different burst number

import csv

# Constants
INST_THROUGHPUT_WINDOW = 1  # seconds
BURST_WINDOW = 0.10         # seconds


with open("browsing_data.csv") as infile:
    reader = csv.DictReader(infile)
    rows = list(reader)

total_bytes_transferred = 0

for row in rows:
    packet_time = float(row['Time'])
    total_bytes_transferred += int(row['Length'])

    if packet_time > 0:
        average_throughput = total_bytes_transferred / packet_time
    else:
        average_throughput = 0

    row['Avg Throughput'] = average_throughput

    # Get packets preceding the current packet within a specified time window

print(rows)
print(total_bytes_transferred)