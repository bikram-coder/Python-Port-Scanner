import socket
import sys
from datetime import datetime

# Target definition (Nmap's legal scanning server)
target_ip = "scanme.nmap.org"

# Banner
print("-" * 50)
print(f"Scanning Target: {target_ip}")
print(f"Time started: {str(datetime.now())}")
print("-" * 50)

try:
    # Scanning ports 1 to 100 for a quick test
    for port in range(1, 101):  
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(1)
        result = sock.connect_ex((target_ip, port))
        
        if result == 0:
            print(f"Port {port}: OPEN")
            
        sock.close()

except KeyboardInterrupt:
    print("\nExiting Program.")
    sys.exit()
    
except socket.error:
    print("\nServer not responding.")
    sys.exit()