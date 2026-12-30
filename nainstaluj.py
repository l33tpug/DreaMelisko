#!/usr/bin/env python3
"""Nahrá DreaMeliško do vysávača (bez rootu).

  python3 nainstaluj.py --ip 192.168.1.50 --token <32 znakov>

Vysávač si hotový balík stiahne priamo z GitHubu.

  --lokalne      použije vlastný balík z dist/dreamelisko.tar.gz
  --iba-server   iba sprístupní vlastný balík v sieti a vypíše údaje
"""
import argparse
import hashlib
import json
import os
import socket
import sys
import threading
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

GITHUB = "https://raw.githubusercontent.com/l33tpug/DreaMelisko/main/dist/"
BALIK = Path(__file__).resolve().parent / "dist" / "dreamelisko.tar.gz"


def moja_ip(ip_robota):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.connect((ip_robota, 9))
        return s.getsockname()[0]


def vytvor_server(data, port):
    class Handler(BaseHTTPRequestHandler):
        def do_HEAD(self):
            self.odpoved(False)

        def do_GET(self):
            self.odpoved(True)

        def odpoved(self, telo):
            if self.path != f"/{BALIK.name}":
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", "application/gzip")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            if telo:
                self.wfile.write(data)

    return ThreadingHTTPServer(("0.0.0.0", port), Handler)


def balik_z_githubu(lang):
    try:
        with urllib.request.urlopen(GITHUB + "balik.json", timeout=20) as r:
            info = json.load(r)
    except (OSError, ValueError) as e:
        sys.exit(f"Údaje o balíku sa nepodarilo stiahnuť z GitHubu: {e}")
    return {"id": lang, "url": GITHUB + info["subor"], "md5": info["md5"], "size": info["size"]}


def stav(robot):
    """Vráti stav inštalácie (downloading, success, ...) alebo None."""
    try:
        odpoved = robot.send("get_properties", [{"did": "stav", "siid": 7, "piid": 3}])
        return json.loads(odpoved[0]["value"]).get("state")
    except Exception:  # robot počas inštalácie občas neodpovie
        return None


def nahraj(robot, hodnota):
    # MIoT: siid 7 = zvuk, piid 4 = nastavenie hlasového balíka
    odpoved = robot.send("set_properties", [
        {"did": "hlas", "siid": 7, "piid": 4,
         "value": json.dumps(hodnota, separators=(",", ":"))}])
    if not odpoved or odpoved[0].get("code") != 0:
        sys.exit(f"Vysávač príkaz odmietol: {odpoved}")
    print("Vysávač príkaz prijal, čakám na stiahnutie...")
    posledny, zacalo = None, False
    for _ in range(60):
        time.sleep(3)
        s = stav(robot)
        if s and s != posledny:
            print(f"  {s}")
            posledny = s
        if s and s != "success":
            zacalo = True
        if s and "fail" in s.lower():
            sys.exit("Inštalácia zlyhala.")
        # „success“ hneď na začiatku môže byť ešte z predchádzajúceho balíka
        if s == "success" and zacalo:
            print("Hotovo. Vyskúšaj „nájdi robota“ (hláška 45).")
            return
    print("Dokončenie sa nepodarilo potvrdiť. Vyskúšaj „nájdi robota“ (hláška 45).")


def main():
    p = argparse.ArgumentParser(description="Nahrá DreaMeliško do vysávača Dreame")
    p.add_argument("--ip", required=True, help="IP adresa vysávača")
    p.add_argument("--token", default=os.environ.get("DREAME_TOKEN"),
                   help="token vysávača (alebo premenná DREAME_TOKEN)")
    p.add_argument("--lang", default="ML", help="ID balíka, nesmie byť EN (predvolené ML)")
    p.add_argument("--lokalne", action="store_true", help="použije balík z priečinka dist")
    p.add_argument("--iba-server", action="store_true", help="iba sprístupní balík z dist a vypíše údaje")
    p.add_argument("--port", type=int, default=8765, help="port pre --lokalne a --iba-server")
    a = p.parse_args()

    if a.lang.upper() == "EN":
        sys.exit("ID EN je vstavaný balík a nedá sa prepísať.")
    if not a.iba_server:
        if not a.token:
            sys.exit("Chýba --token")
        try:
            from miio import Device
        except ImportError:
            sys.exit("Chýba python-miio: pip install python-miio")

    if not (a.lokalne or a.iba_server):
        nahraj(Device(a.ip, a.token), balik_z_githubu(a.lang))
        return

    if not BALIK.exists():
        sys.exit(f"Balík neexistuje: {BALIK}")
    data = BALIK.read_bytes()
    hodnota = {"id": a.lang, "url": f"http://{moja_ip(a.ip)}:{a.port}/{BALIK.name}",
               "md5": hashlib.md5(data).hexdigest(), "size": len(data)}
    server = vytvor_server(data, a.port)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        if a.iba_server:
            print(f"URL:           {hodnota['url']}\nLanguage/id:   {a.lang}\n"
                  f"Hash/md5:      {hodnota['md5']}\nSize:          {hodnota['size']}\n\nCtrl+C ukončí server.")
            threading.Event().wait()
        nahraj(Device(a.ip, a.token), hodnota)
    except KeyboardInterrupt:
        print()
    finally:
        server.shutdown()


if __name__ == "__main__":
    main()
