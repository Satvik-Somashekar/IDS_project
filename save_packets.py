from scapy.all import sniff,wrpcap

packets = sniff(count=40)

wrpcap ("capture.pcap",packets)

print ("Saved 40 packets to capture.pcap!")
