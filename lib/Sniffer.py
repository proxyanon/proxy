import socket, struct, os, Utils

class Sniffer(Utils):

    socket_proto: int = socket.IPPROTO_TCP if os.name == "nt" else socket.IPPROTO_IP
    hostname: str = socket.gethostbyname(socket.gethostname())

    def __init__(self: object, target: str, protcol: str = "HTTP", verbose: bool = True) -> None:

        Utils.__init__(self, verbose)

        self.target = target
        self.protocol = protcol
        self.verbose = verbose
        self.hostname: str = self.hostname
        self.server: socket.socket = socket.socket(socket.AF_INET, socket.SOCK_RAW, self.socket_proto)
        self.client: socket.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        self.running: bool = False
    
    def start(self: object) -> None:

        self.log_info("\n[+] Rembeber start an arpspoof before running this script!!!!!!!!!!!!\n")

        self.running = True        
        self.server.bind((self.hostname, 0))
        self.server.setsockopt(socket.IPPROTO_IP | socket.IPPROTO_TCP, socket.IP_HDRINCL, self.socket_proto)
        self.server.ioctl(socket.SIO_RCVALL, socket.RCVALL_ON)

        while self.running:
            
            try:

                packet, addr = self.server.recvfrom(65565)
                self.parse_packet(packet)

                if addr[0] == self.hostname:
                    continue

                if addr[0] != self.target:
                    continue

                parsed_packet: bytes = self.parse_packet(packet)

                if self.protocol == "HTTP":
                    self.parse_http_packet(parsed_packet: bytes)

            except Exception as e:
                self.log_error(e)

            else:
                self.log_info("[-] Sniffer stopped")
                break

        self.stop()
    
    def stop(self: object) -> None:
        
        self.running = False
        
        self.log_info("[-] Sniffer stopping...")

        try:
            
            self.server.ioctl(socket.SIO_RCVALL, socket.RCVALL_OFF)
            self.client.close()
            self.server.close()

        except Exception as e:
            self.log_error(e)

    def main(self: object) -> None:
        self.start()


if __name__ == "__main__":
    sniifer: Sniffer = Sniffer("0.0.0.0", "HTTPS0", True)
    sniifer.main()