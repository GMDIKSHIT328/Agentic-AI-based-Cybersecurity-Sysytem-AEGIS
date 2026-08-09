from collections import defaultdict
import random
from typing import Callable, Optional

traffic_data = defaultdict(int)

def generate_traffic():
    ip = f"192.168.1.{random.randint(2, 20)}"
    requests = random.randint(1, 70)
    return ip, requests

def process_packet(packet):
    try:
        from scapy.layers.inet import IP
        if packet.haslayer(IP):
            src_ip = packet[IP].src
            size = len(packet)
            traffic_data[src_ip] += 1
            return src_ip, size, traffic_data[src_ip]
    except Exception:
        pass
    return None

def sniff_packets(callback: Callable, duration: int = 10,
                  interface: Optional[str] = None):
    from scapy.all import sniff

    def handler(packet):
        result = process_packet(packet)
        if result:
            callback(*result)

    sniff(prn=handler, timeout=duration, iface=interface, store=False)
