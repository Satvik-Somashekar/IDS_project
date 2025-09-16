import pyshark

cap = pyshark.FileCapture("Capture.pcap")

for pkt in cap:
	print (pkt)