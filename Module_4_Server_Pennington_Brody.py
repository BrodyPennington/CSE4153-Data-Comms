#import socket module
from socket import *
import sys
serverSocket = socket(AF_INET, SOCK_STREAM)
#Prepare a sever socket
serverPort = 8080
# bind the socket to server address and server port
serverSocket.bind(('', serverPort))
# listen to at most 1 connection at a time
serverSocket.listen(1)

while True:
    #Establish the connection
    print('Ready to serve...')
    connectionSocket, addr = serverSocket.accept()
    try:
        # Receive the request message from the client
        message = connectionSocket.recv(1024).decode()
        # Extract the path of the requested object from the message
        filename = message.split()[1]
        # Open the file requested by the client
        f = open(filename[1:])
        outputdata = f.read()
        #Send one HTTP header line into socket
        connectionSocket.send("HTTP/1.1 200 OK\r\n\r\n".encode())
        #Send the content of the requested file to the client
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
            connectionSocket.send("\r".encode())
        connectionSocket.close()
    except IOError:
        #Send response message for file not found
        connectionSocket.send("HTTP/1.1 404 Not Found\r\n\r\n".encode())
        connectionSocket.send("<html><head></head><body><h1>404 Not Found</h1></body></html>\r\n".encode())
        #Close client socket
        connectionSocket.close()
serverSocket.close()
