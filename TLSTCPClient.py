from socket import *
import ssl
import os

print("Working directory:", os.getcwd())

serverName = '10.0.0.87'
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.settimeout(10)

context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
context.load_verify_locations(
    cafile=r"C:\Users\Jordan\OneDrive - Southern Alberta Institute of Technology\Desktop\Phase2\server.crt"
)

tlsSocket = None

try:
    tlsSocket = context.wrap_socket (
        clientSocket,
        server_hostname=serverName
    )

    tlsSocket.connect((serverName, serverPort))

    sentence = input("Input lowercase sentence: ")
    tlsSocket.send(sentence.encode())

    modifiedSentence = tlsSocket.recv(1024)
    print("From Server:", modifiedSentence.decode())

except timeout:
    print("Connection timed out")

except ssl.SSLError as e:
    print("TLS error:", e)

except Exception as e:
    print("Error:", e)

finally:
    if tlsSocket:
        tlsSocket.close()