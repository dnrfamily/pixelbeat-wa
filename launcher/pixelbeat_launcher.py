#!/usr/bin/env python3
"""PixelBeat WA — launcher lisensi untuk instalasi self-hosted.

- Instalasi pertama: mendaftarkan token demo 3 hari ke server lisensi
  https://pixelbeat.my.id/api/license.php dan menyimpannya di
  licence.json (sebelah launcher). Token yang sudah ada dicek statusnya.
- Mode demo/kedaluwarsa/nonaktif: menampilkan pemberitahuan (modal di
  Windows, teks di terminal) berisi kontak support yang diambil dari
  server lisensi — nomor WA bot owner TIDAK ditulis permanen di paket.
- Token aktif/permanen/demo: menjalankan engine Node (backend/wa-engine)
  bila folder program ada di sebelah launcher, lalu membuka dashboard
  lokal di browser. Token nonaktif/kedaluwarsa: program tidak dijalankan.
"""
import json
import os
import subprocess
import sys
import urllib.request
import webbrowser

LICENSE_API = os.environ.get(
    "PIXELBEAT_LICENSE_API", "https://pixelbeat.my.id/api/license.php")
HERE = os.path.dirname(os.path.abspath(__file__))
TOKEN_FILE = os.path.join(HERE, "licence.json")
DASHBOARD_URL = os.environ.get("PIXELBEAT_LOCAL_URL", "http://localhost/pixelbeat/")


def api(action, payload=None):
    req = urllib.request.Request(
        f"{LICENSE_API}?action={action}",
        data=json.dumps(payload or {}).encode(),
        headers={"Content-Type": "application/json",
                 "User-Agent": "PixelBeatWA-Launcher/1.0"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode())


def load_token():
    try:
        with open(TOKEN_FILE, encoding="utf-8") as fh:
            return json.load(fh).get("token", "")
    except Exception:
        return ""


def save_token(token):
    with open(TOKEN_FILE, "w", encoding="utf-8") as fh:
        json.dump({"token": token}, fh)


def notice(title, text):
    print(f"\n{title}\n{text}\n")
    if sys.platform.startswith("win"):
        try:
            import ctypes
            ctypes.windll.user32.MessageBoxW(0, text, title, 0x40)
        except Exception:
            pass


def main():
    token = load_token()
    try:
        if token:
            lic = api("check", {"token": token})["lisensi"]
            if lic["status"] == "tidak_dikenal":
                lic = api("register", {"sumber": "github"})["lisensi"]
                token = lic["token"]
                save_token(token)
        else:
            lic = api("register", {"sumber": "github"})["lisensi"]
            token = lic["token"]
            save_token(token)
    except Exception as exc:  # server lisensi tidak terjangkau
        notice("PixelBeat WA",
               f"Tidak bisa menghubungi server lisensi ({exc}).\n"
               "Periksa koneksi internet lalu jalankan lagi.")
        return 1

    kontak = lic.get("kontak", {})
    kontak_text = (
        f"WhatsApp admin: {kontak.get('wa_link', '-')}\n"
        f"Email support: {kontak.get('email_support', '-')}\n"
        f"Website: {kontak.get('website', '-')}"
    )
    status = lic.get("status", "")
    if status == "demo":
        notice("PixelBeat WA — Mode Demo",
               f"Kamu memakai mode DEMO sampai {lic.get('berlaku_sampai', '-')}.\n"
               "Untuk memakai penuh, beli/langganan modulnya ya:\n" + kontak_text)
    elif status in ("nonaktif", "kedaluwarsa"):
        notice("PixelBeat WA — Lisensi Tidak Aktif",
               f"Status lisensi: {status}. Program tidak dijalankan.\n"
               "Aktifkan/perpanjang lewat admin:\n" + kontak_text)
        return 2
    else:
        print(f"Lisensi {status}, modul: {', '.join(lic.get('modules', [])) or '-'}")

    engine_dir = os.path.join(HERE, "backend", "wa-engine")
    if os.path.isdir(engine_dir):
        print("Menjalankan engine WhatsApp…")
        subprocess.Popen(["node", "server.js"], cwd=engine_dir)
    else:
        print("Folder backend/wa-engine tidak ditemukan di sebelah launcher; "
              "engine tidak dijalankan (lihat README instalasi).")
    webbrowser.open(DASHBOARD_URL)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
