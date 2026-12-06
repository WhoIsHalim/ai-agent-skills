#!/usr/bin/env python3
"""Start one or more local servers, wait for their ports, run a command, tear everything down.

    python3 scripts/with_server.py --server "npm run dev" --port 5173 -- python3 test_checkout.py
    python3 scripts/with_server.py \
        --server "cd api && uvicorn app:main --port 8000" --port 8000 \
        --server "npm run dev" --port 5173 \
        -- python3 test_checkout.py

Every server is started in its own process group and killed on exit, including
on Ctrl-C and on a failing test command, so a failed run does not leave a port
bound for the next one. Standard library only.

Exit codes: 0 the command passed, 1 the command failed, 2 a server never became
ready (the server's own output is printed so you can see why).
"""
import argparse
import os
import signal
import socket
import subprocess
import sys
import time


def port_open(port: int, host: str = "127.0.0.1") -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.3)
        return s.connect_ex((host, port)) == 0


def wait_for(port: int, timeout: float) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        if port_open(port):
            return True
        time.sleep(0.2)
    return False


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--server", action="append", required=True, metavar="CMD",
                    help="shell command that starts a server (repeatable)")
    ap.add_argument("--port", action="append", required=True, type=int,
                    help="port that server listens on, in the same order as --server (repeatable)")
    ap.add_argument("--timeout", type=float, default=60.0, help="seconds to wait for each port (default 60)")
    ap.add_argument("command", nargs=argparse.REMAINDER, help="-- then the command to run")
    args = ap.parse_args()

    if len(args.server) != len(args.port):
        ap.error("each --server needs one --port, in the same order")
    command = args.command[1:] if args.command and args.command[0] == "--" else args.command
    if not command:
        ap.error("nothing to run: pass -- <command>")

    procs = []
    try:
        for cmd, port in zip(args.server, args.port):
            print(f"starting: {cmd} (port {port})", flush=True)
            proc = subprocess.Popen(cmd, shell=True, start_new_session=True,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            procs.append((proc, port))
        for proc, port in procs:
            if not wait_for(port, args.timeout):
                print(f"server on port {port} did not become ready in {args.timeout:.0f}s", file=sys.stderr)
                out = proc.stdout.read() if proc.stdout else ""
                print(out[-4000:], file=sys.stderr)
                return 2
            print(f"ready on port {port}", flush=True)
        return subprocess.call(command)
    except KeyboardInterrupt:
        return 130
    finally:
        for proc, _ in procs:
            if proc.poll() is None:
                try:
                    os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
                    proc.wait(timeout=10)
                except Exception:
                    try:
                        os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
                    except Exception:
                        pass


if __name__ == "__main__":
    sys.exit(main())
