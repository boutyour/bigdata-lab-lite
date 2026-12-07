#!/usr/bin/env python3
"""Compare deux vues (JSON fenêtre -> centimes). Usage : python3 comparer.py vue_a.json vue_b.json"""
import sys
import shopflow as sf

a, b = sf.lire_vue(sys.argv[1]), sf.lire_vue(sys.argv[2])
diff = {k: (a.get(k), b.get(k)) for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)}
print(f"{len(a)} fenêtres contre {len(b)} ; total A = {sum(a.values())/100:,.2f} MAD ; total B = {sum(b.values())/100:,.2f} MAD")
if diff:
    print(f"DIFFÉRENT sur {len(diff)} fenêtres, par exemple :", list(diff.items())[:3]); sys.exit(1)
print("IDENTIQUES")
