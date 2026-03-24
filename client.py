import socket

HOST = "10.105.109.122"  # Server IP
PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

client_socket.send("Hello Server".encode("utf-8"))

data = client_socket.recv(1024)
print("Received from server:", data.decode("utf-8"))

client_socket.close()
