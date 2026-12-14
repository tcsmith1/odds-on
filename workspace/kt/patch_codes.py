NOTE_P = '<p style="margin: 0; font-size: 13px; line-height: 1.5">The U-codes are Sparx Maths topic codes. Type one into Sparx to practise that topic.</p>'

# --- Paper 1 sheet (gen.py) ---
s = open('gen.py').read()
if "from codes import P1NAME" not in s:
    s = s.replace("def tier(n):", "from codes import P1NAME\ndef tier(n):", 1)
    old = '''f'<p style="margin: 0; font-size: 12px; line-height: 15px; color: #374151">{sub}</p></div>')'''
    new = '''(f'<p style="margin: 0; font-size: 12px; line-height: 15px; font-weight: 700; letter-spacing: 0.02em; color: {ink}">{" · ".join(P1NAME[name].split())}</p></div>' if P1NAME.get(name) else f'<p style="margin: 0; font-size: 12px; line-height: 15px; font-style: italic; color: #374151">{sub} (no Sparx code)</p></div>'))'''
    assert old in s
    s = s.replace(old, new)
    anchor = "so practise them in combination.</p>"
    assert anchor in s
    s = s.replace(anchor, anchor + "\n" + NOTE_P)
    open('gen.py', 'w').write(s)

# --- Calculator + ranked sheets (gen2.py) ---
s = open('gen2.py').read()
if "from codes import KEY" not in s:
    s = s.replace("from tags import *", "from tags import *\nfrom codes import KEY", 1)
    old = '''f'<p style="margin: 0; font-size: 12px; line-height: 15px; color: #374151; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{sub}</p></div>{right}</div>')'''
    new = '''(f'<p style="margin: 0; font-size: 12px; line-height: 15px; font-weight: 700; letter-spacing: 0.02em; color: {ink}; white-space: nowrap">{" · ".join(KEY[k].split())}</p></div>{right}</div>' if KEY.get(k) else f'<p style="margin: 0; font-size: 12px; line-height: 15px; font-style: italic; color: #374151; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{sub} (no Sparx code)</p></div>{right}</div>'))'''
    assert old in s
    s = s.replace(old, new)
    for anchor in ['so learn them for that."', 'counts for both)."']:
        assert anchor in s, anchor
        s = s.replace(anchor, anchor + ',\n "The U-codes are Sparx Maths topic codes. Type one into Sparx to practise that topic."')
    open('gen2.py', 'w').write(s)
print("patched")
