# Import Python's built-in socket library, which gives us low-level network functions
import socket

target = "192.168.56.1"    # scanning my own machine
ports = range(1, 8090)  # well-known ports, gives 1 through 1024

# Loop through every port number in that list, one at a time
for port in ports:
    
    # Create a new socket object. AF_INET = use IPv4 addresses, SOCK_STREAM = use TCP
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Give up after 0.5 seconds if the port doesn't respond, so the doesn't hang forever
    sock.settimeout(0.5)

    # Try to connect. connect_ex returns 0 on success, or an error number if it fails
    result = sock.connect_ex((target, port))

    # A result of 0 means the connection succeeded, which means something is listening on that port
    if result == 0:
        # f-string lets us drop the port variable straight into the printed text
        print(f"Port {port} is open")

    # Always close the socket to free up the system resource, whether it connected or not
    sock.close()

    