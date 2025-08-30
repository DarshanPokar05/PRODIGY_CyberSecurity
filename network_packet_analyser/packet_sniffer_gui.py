import tkinter as tk
from tkinter import scrolledtext
from scapy.all import sniff, IP, TCP, UDP, Raw
from threading import Thread
from datetime import datetime

class PacketSnifferApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Educational Packet Sniffer Tool")

        self.text_area = scrolledtext.ScrolledText(root, width=100, height=30, bg="black", fg="lime", font=("Courier", 10))
        self.text_area.pack(padx=10, pady=10)

        self.start_btn = tk.Button(root, text="Start Sniffing", command=self.start_sniffing)
        self.start_btn.pack(side=tk.LEFT, padx=10)

        self.stop_btn = tk.Button(root, text="Stop Sniffing", command=self.stop_sniffing, state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT)

        self.sniffing = False

    def start_sniffing(self):
        self.sniffing = True
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        Thread(target=self.sniff_packets, daemon=True).start()

    def stop_sniffing(self):
        self.sniffing = False
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)

    def sniff_packets(self):
        sniff(prn=self.process_packet, store=0, stop_filter=lambda x: not self.sniffing)

    def process_packet(self, packet):
        if IP in packet:
            info = "\n" + "-"*80 + "\n"
            info += f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            info += f"Source IP: {packet[IP].src}\n"
            info += f"Destination IP: {packet[IP].dst}\n"

            if TCP in packet:
                info += "Protocol: TCP\n"
                info += f"Src Port: {packet[TCP].sport}  Dst Port: {packet[TCP].dport}\n"
            elif UDP in packet:
                info += "Protocol: UDP\n"
                info += f"Src Port: {packet[UDP].sport}  Dst Port: {packet[UDP].dport}\n"
            else:
                info += f"Protocol: {packet[IP].proto}\n"

            if Raw in packet:
                try:
                    data = packet[Raw].load.decode(errors="ignore")
                    info += f"Payload:\n{data}\n"
                except:
                    info += "Payload: <Non-decodable binary data>\n"

            self.text_area.insert(tk.END, info)
            self.text_area.yview(tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = PacketSnifferApp(root)
    root.mainloop()