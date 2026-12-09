
import socket

# Create socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Host and port
host = '127.0.0.1'
port = 12345

# Bind server
server_socket.bind((host, port))

# Listen for client
server_socket.listen(1)

print("Server is waiting for client...")

# Accept connection
conn, addr = server_socket.accept()

print("Connected with:", addr)

# Receive message
message = conn.recv(1024).decode('utf-8')

print("Received from client:", message)

# Send response
conn.send("Hello, Client!".encode('utf-8'))

# Close connection
conn.close()
server_socket.close()
