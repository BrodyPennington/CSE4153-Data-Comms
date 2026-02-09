import socket
import time

# Create a UDP socket
clientSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Set a timeout of 1 second
clientSocket.settimeout(1)

serverAddress = ('localhost', 12000)

for seq in range(1, 11):
    # record the send time
    sendTime = time.time()

    message = f'Ping {seq} {sendTime}'

    try:
        # send the ping message to the server
        clientSocket.sendto(message.encode(), serverAddress)
        # wait for the server response
        data, address = clientSocket.recvfrom(1024)
        # record the receive time
        receiveTime = time.time()
        # calculate the RTT
        rtt = (receiveTime - sendTime)
        print(f"Reply from {address[0]}: {data.decode()} RTT={rtt:.4f}s")

    except socket.timeout:
        print(f'Ping {seq} Request timed out')