import socket
import ssl
from datetime import datetime, timezone


def perform_safe_scan(domain: str) -> dict:
    findings: dict = {"checked_at": datetime.now(timezone.utc).isoformat()}

    addresses = sorted({addr[4][0] for addr in socket.getaddrinfo(domain, 443, proto=socket.IPPROTO_TCP)})
    findings["dns"] = {"resolves": bool(addresses), "addresses": addresses}

    ctx = ssl.create_default_context()
    tls_data: dict = {"handshake_ok": False}
    try:
        with socket.create_connection((domain, 443), timeout=5) as sock:
            with ctx.wrap_socket(sock, server_hostname=domain) as secure_sock:
                cert = secure_sock.getpeercert()
                tls_data.update(
                    {
                        "handshake_ok": True,
                        "cipher": secure_sock.cipher()[0] if secure_sock.cipher() else None,
                        "tls_version": secure_sock.version(),
                        "subject": cert.get("subject", []),
                        "issuer": cert.get("issuer", []),
                        "not_after": cert.get("notAfter"),
                    }
                )
    except Exception as exc:
        tls_data["error"] = str(exc)

    findings["tls"] = tls_data
    findings["risk_summary"] = "Informational defensive metadata only"
    return findings
