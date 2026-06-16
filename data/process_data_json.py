import json
import pandas as pd

input_file = "streaming_data.json"
output_file = "streaming_data.csv"

# Read the JSON file
with open(input_file, 'r') as f:
    data = json.load(f)

# Extract data from each block
rows = []
for block in data:
    source = block.get('_source', {})
    layers = source.get('layers', {})
    frame = layers.get('frame', {})
    ipv6 = layers.get('ipv6', {})

    # Only one of these should be present in each block
    udp = layers.get('udp', {})
    tcp = layers.get('tcp', {})

    row = {
        'frame_time': frame.get('frame.time', ''),
        'frame_len': frame.get('frame.len', ''),
        'frame_time_delta': frame.get('frame.time_delta', ''),
        'frame_time_relative': frame.get('frame.time_relative', ''),
        'ipv6_src': ipv6.get('ipv6.src', ''),
        'ipv6_dst': ipv6.get('ipv6.dst', ''),
    }

    if udp != {}:
        row["transport_protocol"] = "UDP"
        row["srcport"] = udp.get('udp.srcport')
        row["dstport"] = udp.get('udp.dstport')
    elif tcp != {}:
        row["transport_protocol"] = "TCP"
        row["srcport"] = tcp.get('tcp.srcport')
        row["dstport"] = tcp.get('tcp.dstport')
    
    rows.append(row)

df = pd.DataFrame(rows)
df.to_csv(output_file, index=False)

print(f"Successfully converted {input_file} to {output_file}")