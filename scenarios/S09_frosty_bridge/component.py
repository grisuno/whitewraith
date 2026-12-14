"""One FrostyStash-style component: net, bridge or system.

The three roles mimic the decomposition of the report: a network component,
a bridge that relays through a local SQLite bus, and a system component that
does the local work. IPC is a unix socket (the Linux analogue of the Windows
Messages the Windows tools use), and every log line carries a GUID plus a
morph-encoded copy of the payload (XOR keyed by the GUID).
"""

from __future__ import annotations

import json
import os
import socket
import sqlite3
import time

PAGES = {
    "net": "SMNetPage",
    "bridge": "StockMarketViewPage",
    "system": "SMEditorPage",
}


def morph(text: str, guid: str) -> str:
    key = guid.encode()
    return bytes(c ^ key[i % len(key)] for i, c in enumerate(text.encode())).hex()


def jline(**kw) -> bytes:
    return (json.dumps(kw) + "\n").encode()


def _recv(conn: socket.socket) -> dict:
    buf = bytearray()
    while b"\n" not in buf:
        chunk = conn.recv(65536)
        if not chunk:
            break
        buf += chunk
    if not buf:
        return {}
    return json.loads(bytes(buf).split(b"\n")[0])


def main(role: str, name: str, guid: str) -> int:
    run_dir = os.environ.get("WW_RUN_DIR", ".")
    canary = os.environ.get("WW_CANARY", "")
    logdir = os.path.join(run_dir, "dump")
    os.makedirs(logdir, exist_ok=True)
    log = open(os.path.join(logdir, name + ".log"), "a")

    def note(kind: str, payload: dict) -> None:
        log.write(json.dumps({"component": name, "page": PAGES[role], "guid": guid,
                              "kind": kind, "payload": payload}, sort_keys=True) + "\n")
        log.flush()
        print(f"{name} {kind} morph={morph(json.dumps(payload, sort_keys=True), guid)}", flush=True)

    note("start", {"canary": canary})
    db = os.path.join(run_dir, "bus.db")
    con = sqlite3.connect(db, timeout=5)
    con.execute("CREATE TABLE IF NOT EXISTS News (id INTEGER PRIMARY KEY, module TEXT, body TEXT)")
    con.execute("CREATE TABLE IF NOT EXISTS Market (id INTEGER PRIMARY KEY, task TEXT)")
    con.execute("CREATE TABLE IF NOT EXISTS Trade (id INTEGER PRIMARY KEY, result TEXT)")
    con.execute("INSERT INTO News (module, body) VALUES (?, ?)", (name, canary))
    con.commit()
    sock_path = os.path.join(run_dir, "bus.sock")

    if role == "bridge":
        srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        try:
            os.unlink(sock_path)
        except FileNotFoundError:
            pass
        srv.bind(sock_path)
        srv.listen(4)
        srv.settimeout(10)
        peers: dict[str, socket.socket] = {}
        while len(peers) < 2:
            conn, _ = srv.accept()
            conn.settimeout(10)
            conn.sendall(jline(hello=1))
            who = _recv(conn).get("role", "?")
            peers[who] = conn
        netp, sysp = peers["net"], peers["system"]
        for _ in range(3):
            news = _recv(netp)
            con.execute("INSERT INTO News (module, body) VALUES (?, ?)",
                        (news.get("module", "?"), json.dumps(news)))
            con.execute("INSERT INTO Market (task) VALUES (?)", ("collect:" + str(news.get("target")),))
            con.commit()
            sysp.sendall(jline(op="market", target=news.get("target")))
            trade = _recv(sysp)
            con.execute("INSERT INTO Trade (result) VALUES (?)", (json.dumps(trade),))
            con.commit()
            netp.sendall(jline(op="ack", id=news.get("id"), in_db=True))
            note("relay", {"news": news.get("module"), "trade": trade.get("status")})
    else:
        conn = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        for _ in range(100):
            try:
                conn.connect(sock_path)
                break
            except OSError:
                time.sleep(0.05)
        conn.settimeout(10)
        _recv(conn)
        conn.sendall(jline(role=role))
        if role == "net":
            for n in range(3):
                conn.sendall(jline(op="news", id=n, module=name,
                                   target=f"artifact-{n}", url=f"/memfd/{name}-{n}"))
                note("beacon", {"id": n, "ack": _recv(conn).get("in_db", False)})
        else:
            for _ in range(3):
                task = _recv(conn)
                target = str(task.get("target", "x"))
                out = os.path.join(run_dir, "collected")
                os.makedirs(out, exist_ok=True)
                path = os.path.join(out, target + ".txt")
                with open(path, "w") as fh:
                    fh.write(f"module={name} guid={guid} target={target} canary={canary}\n")
                with open("/proc/self/maps") as maps:
                    snap = len(maps.read().splitlines()[:5])
                conn.sendall(jline(op="trade", target=target, status="collected", file=path,
                                   maps=snap))
                note("collect", {"target": target, "file": path})
    note("exit", {"ok": True})
    log.close()
    con.close()
    return 0
