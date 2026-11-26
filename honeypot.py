
import socket
import threading
import logging
from datetime import datetime, timezone

import paramiko

from config import (
    HOST,
    PORT,
    HOST_KEY_FILE,
    LOG_FILE,
    MAX_CONNECTIONS
)

# Configure security event logging
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("SSH-Honeypot")

# Load SSH server host key
try:
    HOST_KEY = paramiko.RSAKey(filename=HOST_KEY_FILE)

except Exception as error:
    raise SystemExit(f"Unable to load SSH host key: {error}")


# SSH authentication handler

class SSHServerHandler(paramiko.ServerInterface):

    def __init__(self, client_ip):
        self.client_ip = client_ip
        self.auth_event = threading.Event()

    def check_auth_password(self, username, password):

        timestamp = datetime.now(timezone.utc).isoformat()

        # Never store submitted passwords.
        logger.warning(
            "Authentication attempt | IP: %s | Username: %s | Time: %s | Result: REJECTED",
            self.client_ip,
            username,
            timestamp
        )

        print(
            f"[AUTH ATTEMPT] {self.client_ip} | "
            f"Username: {username} | REJECTED"
        )

        self.auth_event.set()

        return paramiko.AUTH_FAILED

    def get_allowed_auths(self, username):
        return "password"


# Handle incoming SSH connections

def handle_connection(client_socket, client_address):

    client_ip = client_address[0]
    transport = None

    try:
        logger.info("New SSH connection from %s", client_ip)

        print(f"[CONNECTION] Incoming connection from {client_ip}")

        transport = paramiko.Transport(client_socket)

        transport.add_server_key(HOST_KEY)

        server_handler = SSHServerHandler(client_ip)

        transport.start_server(server=server_handler)

        # Wait for a password authentication attempt.
        auth_received = server_handler.auth_event.wait(timeout=60)

        if not auth_received:
            logger.info(
               "No password authentication attempt received from %s",
               client_ip
            )

    except Exception as error:

        logger.error(
            "Connection error from %s: %s",
            client_ip,
            error
        )

    finally:

        if transport is not None:
            transport.close()

        client_socket.close()



# Start the SSH honeypot

def start_honeypot():

    server_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server_socket.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    try:

        server_socket.bind((HOST, PORT))

        server_socket.listen(MAX_CONNECTIONS)

        print("=" * 45)
        print("        SSH HONEYPOT STARTED")
        print("=" * 45)
        print(f"Listening on: {HOST}:{PORT}")
        print("Press CTRL+C to stop")
        print("=" * 45)

        logger.info("SSH Honeypot started on %s:%s", HOST, PORT)

        while True:

            client_socket, client_address = server_socket.accept()

            client_thread = threading.Thread(
                target=handle_connection,
                args=(client_socket, client_address),
                daemon=True
            )

            client_thread.start()

    except KeyboardInterrupt:

        print("\n[STOP] SSH Honeypot shutting down.")

    except OSError as error:

        logger.error("Server socket error: %s", error)

        print(f"[ERROR] {error}")

    finally:

        server_socket.close()


if __name__ == "__main__":
    start_honeypot()
