#!/usr/bin/env python3
"""Check repository-local Markdown link targets and heading fragments."""
from pathlib import Path
import re, urllib.parse, sys, unicodedata
root=Path(__file__).resolve().parents[1]
def anchors(p):
 if not p.is_file():return set()
 text=p.read_text(encoding="utf-8")
 found=set(re.findall(r'<(?:a|span|div)\s+[^>]*id=["\']([^"\']+)',text))
 counts={}
 for line in text.splitlines():
  m=re.match(r'^#{1,6}\s+(.+?)\s*#*$',line)
  if not m:continue
  name=unicodedata.normalize("NFC",m[1]).lower().replace(" ","-")
  name=re.sub(r'[^\w\-]','',name,flags=re.UNICODE)
  count=counts.get(name,0);counts[name]=count+1
  found.add(name if count==0 else f"{name}-{count}")
 return found
bad=[];n=0;files=sorted(p for p in root.rglob("*.md") if ".git" not in p.parts)
for p in files:
 text=p.read_text(encoding="utf-8")
 text=re.sub(r'^\s*(?:\x60{3}|~{3}).*?^\s*(?:\x60{3}|~{3})','',text,flags=re.M|re.S)
 links=re.findall(r'\]\(([^)]+)\)',text)+re.findall(r'^\s*\[[^\]]+\]:\s+(\S+)',text,re.M)
 for target in links:
  target=target.strip("<>").strip().split(" ")[0]
  url=urllib.parse.urlsplit(target)
  if url.scheme or url.netloc:continue
  n+=1
  dest=(p.parent/urllib.parse.unquote(url.path)).resolve() if url.path else p
  if not dest.is_relative_to(root) or not dest.exists():bad.append((p.relative_to(root),target,"missing"));continue
  if url.fragment and dest.suffix==".md" and urllib.parse.unquote(url.fragment) not in anchors(dest):bad.append((p.relative_to(root),target,"anchor"))
print(f"{len(files)} Markdown files; {n} relative links; {len(bad)} issues")
for issue in bad:print(*issue)
sys.exit(bool(bad))
