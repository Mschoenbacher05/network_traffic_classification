# Overview

Following from LM6, the plan is to run three different simulations to collect browsing vs streaming data which we can then train our model against.

Scenario 1 (general browsing): Wireshark capture is started, then the user performs several search queries and clicks on links for each search. Continuous searching for ~3 minutes.

Scenario 2 (streaming data): Wireshark capture is started, then the user streams video from a source for ~40 seconds, switches sources, streams for another 40 seconds, etc. Run for ~4 minutes total.

Scenario 3 (Wiki browsing): Decided to implement this scenario as a way to combat an issue with the general browsing scenario. When clicking on random links in Google, there are often embedded mini-players on a site. We would expect these packets to look similar to the ones from Scenario 2. In contrast, Wiki pages do not contain video, so this may provide better contrast for the model. We started the Wireshark capture, then continuously clicked on Wiki links for ~3 minutes.

# Data Processing

We ran three data captures on Wireshark. The results are the "\_\_\_\_\_raw.pcapng" files. From this we restricted to incoming packets using TLS and QUIC application layer protocols. These are the protocols used by Google chrome. The filter I used on the original data captures is documented [here](./tls_quic_filter.txt). Note: The data captures for general\_browsing and streaming\_data were done back-to-back. The third (wiki\_browsing) was done the day after, so client IP is different as well as the timestamps for the packets.

These filtered packets were then exported to JSON format using built-in Wireshark functionality. These JSON files are too large to include in the repository. Then for each JSON file, these were run against the [process\_data\_json.py](./process_data_json.py) script to create a CSV for easier data parsing. The result are the files inside csv directory.

# Scripts

process\_data\_json.py: Used to process my exported Wireshark packets in JSON format to a more readable CSV format

process\_data.py: INCOMPLETE - generate information for each packet on traffic patterns