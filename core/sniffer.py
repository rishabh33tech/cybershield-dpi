from scapy.all import sniff, IP

from database.connection import SessionLocal
from database.models import PacketLog


def process_packet(packet):
    if packet.haslayer(IP):

        src = packet[IP].src
        dst = packet[IP].dst
        proto = str(packet[IP].proto)
        length = len(packet)

        print(
            f"Source: {src} -> "
            f"Destination: {dst} | "
            f"Protocol: {proto}"
        )

        db = SessionLocal()

        packet_log = PacketLog(
            source_ip=src,
            destination_ip=dst,
            protocol=proto,
            length=length
        )

        db.add(packet_log)
        db.commit()
        db.close()


def start_sniffer():
    print("Starting Packet Capture...\n")

    sniff(
        prn=process_packet,
        store=False
    )