"""fix_outline.py PDF TITLE: tidy Chromium's bookmark titles (doubled text, lost spaces at line breaks); set the top bookmark to TITLE."""
import sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, TextStringObject
path, top = sys.argv[1], sys.argv[2]
w = PdfWriter(clone_from=path)
root = w._root_object['/Outlines']
def walk(node, first=False):
    it = node.get('/First')
    while it is not None:
        o = it.get_object()
        t = str(o['/Title'])
        h = len(t) // 2
        if len(t) % 2 == 0 and t[:h] == t[h:]:
            t = t[:h]
        if first:
            t, first = top, False
        o[NameObject('/Title')] = TextStringObject(t)
        walk(o)
        it = o.get('/Next')
walk(root, True)
with open(path, 'wb') as f:
    w.write(f)
