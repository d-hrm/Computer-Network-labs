# Lab 2: UDP Pinger Lab
# Harumi Ueda
# CS 441
#
# This program ...
#   - sends the ping message using UDP
#   - print the response message from server, if any
#   - calculate and print the round trip time (RTT), in seconds, of each packet
from socket import *
import time

# prepare UDP socket
clientSocket = socket(AF_INET, SOCK_DGRAM) # SOCK_DGRAM for UDP socket
clientSocket.settimeout(1)

for i in range(1, 11):
    timeStamp = time.time()
    message = f"Ping {i} {timeStamp}"

    try:
        start_time = time.time()

        # sends the data to the destination without establish the connection
        #   - sendto(data, destination(IP address and port as tuple type))
        clientSocket.sendto(message.encode(), ("host.docker.internal", 12000))

        # receive data and address from the socket
        #   - recvfrom(max bytes) returns tuple type
        #   - python can assign two values to each variable
        response, server = clientSocket.recvfrom(1024)

        end_time = time.time()
        # calculate the time
        responseTime = end_time - start_time
        # print out the result
        print(f"{response.decode()} RTT={responseTime:.6f} sec")

    except TimeoutError: # TimeoutError is fine for python 3.13
        print("Request timed out")

clientSocket.close()