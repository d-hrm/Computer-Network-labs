

import ssl
from socket import *
msg = "\r\n I love computer networks!"
endmsg = "\r\n.\r\n"
# Choose a mail server (e.g. Google mail server) and call it mailserver
mailserver = ("localhost", 1025)  # 587 or 465 for gmail, 1025 for localhost


# Create socket called clientSocket and establish a TCP connection with mailserver
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect(mailserver)

# Receive the message from the server
recv = clientSocket.recv(1024).decode()
print(recv)

# if the first three letters are not 220, then display the error message
if recv[:3] != '220': # 220 means the server is working correctly
    print('220 reply not received from server.')


# Send HELO command and print server response.
# - identify the domain name of the sending host to SMTP
heloCommand = 'HELO Alice\r\n'
clientSocket.send(heloCommand.encode())
recv1 = clientSocket.recv(1024).decode()
print(recv1)
if recv1[:3] != '250': # 250 means mail action is completed
    print('250 reply not received from server.')

# identify the sender
starttlsCommand = 'STARTTLS\r\n'
clientSocket.send(starttlsCommand.encode())
recv1a = clientSocket.recv(1024).decode()
print(recv1a)
if recv1[:3] != '220': # 220 means ready to start TLS
    print('220 reply not received from server.')

# context = ssl.create_default_context()
# clientSocket = context.wrap_socket(clientSocket, server_hostname="smtp.gmail.com")


# Send MAIL FROM command and print server response.
# MAIL FORM - tell the information about the sender
mailFrom = "MAIL FROM:<sunoilstarred@gmail.com>\r\n"
clientSocket.send(mailFrom.encode())
recv2 = clientSocket.recv(1024).decode()
print(recv2)
if recv2[:3] != '250':
    print('250 reply not received from server.')

# Send RCPT TO command and print server response.
# RCPT TO -tell the information about the receiver
rcptTo = "RCPT TO:<hueda2@horizon.csueastbay.edu>\r\n"
clientSocket.send(rcptTo.encode())
recv3 = clientSocket.recv(1024).decode()
print(recv3)
if recv3[:3] != '250':
    print('250 reply not received from server.')

# Send DATA command and print server response.
# DATA - tell the server that the body of the mail starts
data = "DATA\r\n"
clientSocket.send(data.encode())
recv4 = clientSocket.recv(1024).decode()
print(recv4)
if recv4[:3] != '354': # 354 means waiting for the mail input
    print('354 reply not received from server.')

# Send message data.
# msg.encode() - encode the data that can be sent through the socket
clientSocket.send(msg.encode())

# Message ends with a single period.
clientSocket.send(endmsg.encode())
recv5 = clientSocket.recv(1024).decode()
print(recv5)
if recv5[:3] != '250':
    print('250 reply not received from server.')

# Send QUIT command and get server response.
# QUIT - the client sends the signal to end the session
quitCmd = "QUIT\r\n"
clientSocket.send(quitCmd.encode())
recv6 = clientSocket.recv(1024).decode()
print(recv6)
if recv6[:3] != '221': # 221 means the signal that end the session
    print('221 reply not received from server.')