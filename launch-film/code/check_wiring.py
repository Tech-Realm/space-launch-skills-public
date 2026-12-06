#!/usr/bin/env python3
"""Cross-file HyperFrames wiring check (what lint cannot see): every host slot's data-composition-id must equal
the template root's data-composition-id and its window.__timelines key, and style/script must be inside <template>.
usage: check_wiring.py <film_dir>"""
import os, re, sys
d = sys.argv[1] if len(sys.argv) > 1 else "film"
host = open(os.path.join(d, "index.html")).read()
bad = 0
for m in re.finditer(r'<div[^>]*data-composition-id="([^"]+)"[^>]*data-composition-src="([^"]+)"', host):
    cid, src = m.groups()
    t = open(os.path.join(d, src)).read()
    tpl = re.search(r"<template>(.*)</template>", t, re.S)
    ok = bool(tpl) and ('data-composition-id="%s"' % cid) in tpl.group(1) and ('__timelines["%s"]' % cid) in tpl.group(1) \
        and "<style>" in tpl.group(1) and "<style>" not in t.split("<template>")[0]
    print(("PASS " if ok else "FAIL ") + "%s -> %s" % (cid, src))
    bad += not ok
print("RESULT", "OK" if not bad else "FAIL")
sys.exit(1 if bad else 0)
