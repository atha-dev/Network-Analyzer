import socket
import ipaddress

hostname = socket.gethostname()

try:
    ip_address = socket.gethostbyname(hostname)

    print("=== NETWORK ANALYZER ===")
    print("Hostname:", hostname)
    print("IP Address:", ip_address)

    ip = ipaddress.ip_address(ip_address)

    print("Status: IP valid")

    if ip.is_private:
        print("Jenis IP: Privat")
    else:
        print("Jenis IP: Publik")

except ValueError:
    print("IP tidak valid")

except OSError:
    print("Gagal mendapatkan IP")
