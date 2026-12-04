"""Read the identity of an instrument over a raw TCP SCPI socket."""

import argparse
import socket

MAX_REPLY_BYTES = 4096


def identify(host, port=5025, timeout=2.0):
    try:
        connection = socket.create_connection((host, port), timeout=timeout)
    except socket.gaierror as error:
        raise RuntimeError(f"Address resolution failed for {host}: {error}") from error
    except OSError as error:
        raise RuntimeError(f"TCP connection to {host}:{port} failed: {error}") from error

    try:
        with connection:
            connection.sendall(b"*IDN?\n")
            with connection.makefile("rb") as stream:
                response = stream.readline(MAX_REPLY_BYTES + 1)
    except OSError as error:
        raise RuntimeError(f"SCPI identity exchange failed: {error}") from error

    if len(response) > MAX_REPLY_BYTES or not response.endswith(b"\n"):
        raise RuntimeError("Expected a complete LF-terminated SCPI identity response")
    try:
        identity = response.decode("ascii").strip()
    except UnicodeDecodeError as error:
        raise RuntimeError("SCPI identity response is not ASCII") from error
    if not identity:
        raise RuntimeError("SCPI identity response is empty")
    return identity


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", help="Instrument hostname or IPv4 address")
    parser.add_argument("--port", type=int, default=5025,
                        help="SCPI port (default: %(default)s)")
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("--port must be in the range 1–65535")

    try:
        print(identify(args.host, args.port))
    except RuntimeError as error:
        parser.exit(1, f"{parser.prog}: {error}\n")


if __name__ == "__main__":
    main()
