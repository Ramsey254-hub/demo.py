import socket

s=socket.socket()

print("Socket successfully created")

s.bind(('localhost', 12345))

s.listen(3)

print("waiting for connections...")

while True:
    c, addr = s.accept()
    name = c.recv(1024).decode()
    print('connected with', addr, name)

    c.send(bytes("Welcome to Ramsey's server!","utf-8"))

    c.close()
    