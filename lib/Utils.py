from os import system

class Utils(object):    

    def __init__(self: object, verbose: bool = True) -> None:
        self.verbose = verbose

    def parse_packet(self: object, packet: bytes) -> None:
        pass

    def get_ip_header(self: object, packet: bytes) -> None:
        pass

    def get_tcp_header(self: object, packet: bytes) -> None:
        pass

    def get_tcp_data(self: object, packet: bytes) -> None:
        pass

    def get_tcp_flags(self: object, packet: bytes) -> None:
        pass

    def get_tcp_seq(self: object, packet: bytes) -> None:
        pass

    def get_tcp_ack(self: object, packet: bytes) -> None:
        pass

    def get_tcp_window(self: object, packet: bytes) -> None:
        pass

    def get_tcp_urg(self: object, packet: bytes) -> None:
        pass

    def get_tcp_options(self: object, packet: bytes) -> None:
        pass

    def get_tcp_checksum(self: object, packet: bytes) -> None:
        pass

    def log_info(self: object, message: Exception) -> None:
        if self.verbose: print(f"[!] Exception: {message.__str__()}")

    def log_error(self: object, message: Exception) -> None:
        if self.verbose: print(f"[!] Exception: {message.__str__()}\n[!] Class: {self.__class__.__name__}\n[!] Function: {self.__name__}\n[!] Line: {self.__line__}\n [!] File: {self.__file__}\n [x] Traceback: {self.__traceback__}")