# Python Remote Admin

An educational client-server application built with Python sockets that demonstrates remote system administration concepts such as command execution, file transfer, system information retrieval, and screenshot capture.

## Features

- TCP client-server communication
- Remote command execution
- Remote directory navigation (`cd`)
- System information retrieval (`info`)
- File download from the client (`dl`)
- Remote screenshot capture (`capture`)
- Automatic client reconnection attempts
- Binary file transfer support

## Technologies

- Python 3
- socket
- subprocess
- os
- platform
- Pillow (PIL)

## Project Structure

```text
python-remote-admin/
│
├── serveur/
│   └── main_serveur.py
│
├── client/
│   └── main_client.py
│
├── LICENSE
├── README.md
└── .gitignore
```

## Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/python-remote-admin.git
cd python-remote-admin
```

### Install dependencies

```bash
pip install pillow
```

## Configuration

Both the client and server use the following default configuration:

```python
HOST_IP = "127.0.0.1"
HOST_PORT = 32000
```

You can modify these values to communicate across different machines on the same network.

## Running the Application

### Start the server

Open a terminal:

```bash
python server/server.py
```

The server will wait for an incoming connection.

### Start the client

Open another terminal:

```bash
python client/client.py
```

The client will attempt to connect to the server.

## Available Commands

### Display system information

```text
info
```

Returns information about the operating system and current working directory.

### Change directory

```text
cd Documents
```

Changes the client's current working directory.

### Download a file

```text
dl example.txt
```

Downloads a file from the client machine to the server machine.

### Capture a screenshot

```text
capture screenshot
```

Captures the client's screen and downloads the image as:

```text
screenshot.png
```

### Exit

```text
exit
```

Terminates the connection.

## Example Session

```text
Windows-11-10.0.26100-SP0 : C:\Users\User >

info

Windows-11-10.0.26100-SP0 : C:\Users\User

dl notes.txt

File notes.txt downloaded.

capture desktop

File desktop.png downloaded.
```

## Learning Objectives

This project was created to practice:

- Network programming with sockets
- Client-server architecture
- File transfer over TCP
- Binary data handling
- Remote command execution
- Error handling
- Python standard library usage

## Limitations

- Single-client support
- No authentication
- No encryption
- Designed for educational purposes only
- Not intended for production environments

## Future Improvements

- Multi-client support
- Authentication system
- Encrypted communications
- File upload capability
- Command history
- Threaded communication
- Graphical user interface
- Cross-platform enhancements

## License

This project is licensed under the MIT License.