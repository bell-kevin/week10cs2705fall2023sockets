import socket

# Define the server's IP address and port
server_ip = '127.0.0.1'  # Replace with your server's IP address
server_port = 43210

# Create a socket object
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to the server
client_socket.connect((server_ip, server_port))

print(f"Connected to server at {server_ip}:{server_port}")

# Close the socket
client_socket.close()
