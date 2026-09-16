from pathlib import Path
import socket
import subprocess


def certificate(data):
    cert, key = data / "tls.crt", data / "tls.key"
    if not cert.exists() or not key.exists():
        addresses = {"127.0.0.1"}
        try:
            addresses.update(a[4][0] for a in socket.getaddrinfo(
                socket.gethostname(), None, socket.AF_INET))
        except socket.gaierror:
            pass
        san = ",".join(["DNS:localhost"] + ["IP:" + a for a in sorted(addresses)])
        subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048",
            "-nodes", "-keyout", str(key), "-out", str(cert), "-days", "3650",
            "-subj", "/CN=Minecraft local development", "-addext",
            "subjectAltName=" + san], check=True, capture_output=True)
        key.chmod(0o600)
    return cert, key
