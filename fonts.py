"""Download Bricolage Grotesque and save the two static weights render.py uses."""
import os, urllib.request
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

URL = ('https://raw.githubusercontent.com/google/fonts/main/ofl/bricolagegrotesque/'
       'BricolageGrotesque%5Bopsz%2Cwdth%2Cwght%5D.ttf')
HERE = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(HERE, 'brand', 'bric-variable.ttf')
if not os.path.exists(src):
    urllib.request.urlretrieve(URL, src)
for weight, opsz in ((700, 96), (400, 48)):
    out = os.path.join(HERE, 'brand', f'bric{weight}.ttf')
    if not os.path.exists(out):
        instantiateVariableFont(TTFont(src), {'wght': weight, 'opsz': opsz, 'wdth': 100}).save(out)
print('fonts ready')
