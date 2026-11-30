#!/usr/bin/env python3
"""Build the deployable site/ folder for Cloudflare Pages (or any static host).

    python3 tools/build_site.py

Result:
    site/            The Mochi Lover blog (from minimalistblogger-static/)
    site/apps/       Mochi Apps (from mochi-apps/)
Links between the two are relative ("apps/index.html" and "../index.html"), so the same folder works on
themochilover.pages.dev and later on themochilover.com. README files are left out. site/ is rebuilt from scratch.
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
BLOG = ROOT / "minimalistblogger-static"
APPS = ROOT / "mochi-apps"

if SITE.exists():
    shutil.rmtree(SITE)
ignore = shutil.ignore_patterns("README.md")
shutil.copytree(BLOG, SITE, ignore=ignore)
shutil.copytree(APPS, SITE / "apps", ignore=ignore)

py = sys.executable
subprocess.run([py, str(ROOT / "tools/build_static.py"), "--out", str(SITE), "--apps-url", "apps/index.html"], check=True)
subprocess.run([py, str(ROOT / "tools/build_mochi_apps.py"), "--out", str(SITE / "apps"), "--blog-url", "../index.html"], check=True)
print(f"Site ready in {SITE}")
