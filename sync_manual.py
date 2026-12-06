"""Regenerates the classification table inside USER_MANUAL.md from core.py (single source of truth). Run: python sync_manual.py"""
import os, re
import core, guide
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'USER_MANUAL.md')
def build():
    refs = '\n'.join(f"- {v}" for v in guide.REFS.values())
    return ("<!-- CLASS-TABLE:START -->\n" + core.classification_markdown() + "\n<!-- CLASS-TABLE:END -->", "<!-- REFS:START -->\n" + refs + "\n<!-- REFS:END -->")
def sync():
    s = open(P, encoding='utf-8').read(); t, r = build()
    s = re.sub(r"<!-- CLASS-TABLE:START -->.*?<!-- CLASS-TABLE:END -->", lambda _: t, s, flags=re.S); s = re.sub(r"<!-- REFS:START -->.*?<!-- REFS:END -->", lambda _: r, s, flags=re.S)
    open(P, 'w', encoding='utf-8').write(s)
if __name__ == '__main__': sync(); print('USER_MANUAL.md synchronised with core.py')
