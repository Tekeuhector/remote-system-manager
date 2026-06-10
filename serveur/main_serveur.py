import socket

HOST_IP = "127.0.0.1"
HOST_PORT = 32000
MAX_DATA_SIZE = 1024000

# Partie Connexion
s = socket.socket()
s.bind((HOST_IP, HOST_PORT))
s.listen()

print("En attente de connexion sur", HOST_IP, ", Port :", HOST_PORT)
connection_socket, client_address = s.accept()
print("Connection établie avec ", client_address)
print("")

# Partie Utilisation
while True :
    connection_socket.send("info".encode())
    infos = connection_socket.recv(MAX_DATA_SIZE)
    cmd_envoyé = input(client_address[0] + ", Port : " + str(client_address[1]) + "\n" + infos.decode() + " > ")
    if not cmd_envoyé  :
        continue # Permet de reboucler direct

    cmd_envoyé_split = cmd_envoyé.split(" ")
    file_name = None
    if cmd_envoyé_split[0] == "dl" :
        file_name = " ".join(cmd_envoyé_split[1:])
    if cmd_envoyé_split[0] == "capture" :
        file_name = cmd_envoyé_split[1] + ".png"

    connection_socket.send(cmd_envoyé.encode())
    if cmd_envoyé == "exit":
        break
    cmd_recue = connection_socket.recv(MAX_DATA_SIZE)
    if file_name :
        #print(file_name)
        file = open(file_name, "wb")
        file.write(cmd_recue)
        file.close()
        print("Fichier", file_name, "télécharger.")
        file_name = None
    else :
        print(cmd_recue.decode())

s.close()
connection_socket.close()
