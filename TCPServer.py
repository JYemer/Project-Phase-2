from socket import *
import ssl
serverPort = 12000
serverSocket = socket(AF_INET,SOCK_STREAM)
serverSocket.bind(('',serverPort))
serverSocket.listen()
print('The server is ready to receive')

#Creating SSLContext object to load server certificate and private key
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="server.crt", keyfile="server.key")

def check(sentence):
    try:
        sentenceInt = int(sentence) 
        #Converts server input to int
        valuex = sentenceInt % 2
        #Modulo to check if even or odd
        if valuex == 1:
            answer = "Odd"
            
        else:
            answer = "Even"
    except ValueError:
        answer = "Please input a whole number"
        #Error catching
    except TypeError:
        answer = "Please input a whole number"
        #Error catching
    
    return answer
while True:
    connectionSocket, addr = serverSocket.accept()
    #Wrapping accepted socket with TLS
    connectionSocket = context.wrap_socket(connectionSocket, server_side=True)

    sentence = connectionSocket.recv(1024).decode()
    isEvenOrOdd = check(sentence)
    connectionSocket.send(isEvenOrOdd.encode())
    connectionSocket.close()
    #References

