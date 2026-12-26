#!/usr/bin/env python3
"""
Root entry point to launch the Vijayraj Gems and Jewellery Shop web application.
Delegates directly to backend/app.py.
"""
import os
import sys

base_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.join(base_dir, 'backend')
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

if sys.platform == 'win32':
    try:
        if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        if sys.stderr and hasattr(sys.stderr, 'reconfigure'):
            sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

import threading
import time
import webbrowser

from app import app, Config


def open_browser():
    """Open default browser to the web app URL after server starts."""
    time.sleep(1.2)
    url = f"http://127.0.0.1:{Config.PORT}"
    print(f"[OK] Opening browser at {url}")
    webbrowser.open(url)


if __name__ == '__main__':
    # Only run background checks and browser launcher once (avoid duplicate in Werkzeug reloader)
    is_reloader_child = os.environ.get('WERKZEUG_RUN_MAIN') == 'true'

    if not is_reloader_child:
        threading.Thread(target=open_browser, daemon=True).start()

    print("=" * 60)
    print("Vijayraj Gems & Jewellery Shop Management System")
    print("=" * 60)
    print(f"Server URL:  http://127.0.0.1:{Config.PORT}")
    print(f"Debug Mode:  {Config.DEBUG}")
    print(f"Frontend:    {os.path.join(base_dir, 'frontend')}")
    print(f"Backend:     {backend_dir}")
    print("Mode:        Pure Server-Side Jinja2 (Zero API Layer)")
    print("=" * 60)
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
