# Lab 1 : Web Server Lab
# Harumi Ueda
# CS 441
# This program ...
#   - prepares the socket for the network connection
#   - receives the request from the client
#   - sends the response to the client


from idlelib.outwin import file_line_pats
from socket import * #import socket module
import sys # to terminate the program

# Prepare a server socket
# The socket bind with IP address and port, and waiting for the connection from client
serverSocket = socket(AF_INET, SOCK_STREAM) # AF_INET for IPv4, SOCK_STREAM for TCP type
# server port can be any between 1024-49151
serverSocket.bind(('', 8080)) # ''  = using the IP address that is assigned to machine
serverSocket.listen(1) # waiting for the connection with queue 1

while True :
    # Establish the connection
    print('Ready to serve...')
    connectionSocket, addr = serverSocket.accept() #server accepts the request from client

    try :
        # receive the data (max 512 bytes, depends on env), change to string type, and assign to message
        message = connectionSocket.recv(512).decode()
        filename = message.split()[1] # get the first element of string array splitting with spaces
        f = open(filename[1:])
        outputdata = f.read()
        #Send one HTTP header line into socket
        connectionSocket.send("HTTP/1.1 200 OK\r\n\r\n".encode())
        # HTTP/1.1 : protocol version
            # HTTP/1.0: not efficient since it disconnects every request
            # HTTP/2: binary type, the header is handled by the system
            # HTTP/3: UDP based protocol, the header is handled by the system
        # 200 : status code (=succeed, file is found )
        # OK : human language to show it is successful
        # \r\n\r\n : status ended and header ended (carriage return and line feed)


        # send each letter
        for i in range(0, len(outputdata)):
             connectionSocket.send(outputdata[i].encode())
        connectionSocket.send("\r\n".encode())

        # end the connection with client
        connectionSocket.close()

    except IOError:
        #Send resonse message for file not found
        # Header (tell the status)
        connectionSocket.send("HTTP/1.1 404 Not Found\r\n\r\n".encode())
        # Display the error
        connectionSocket.send("<html><h1> 404 Not Found</h1></html>".encode())
        #Close client socket
        connectionSocket.close()

serverSocket.close()
sys.exit() #Terminate the program after sending the corresponding data



