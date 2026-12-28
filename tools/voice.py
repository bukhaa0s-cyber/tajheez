"""Makes public/voice/ from the npm package @echogarden/espeak-ng-emscripten (GPL-3.0): the same program with only the five languages the app uses.
Run: python3 tools/voice.py <path of the unpacked package>"""
import re,sys,pathlib
src=pathlib.Path(sys.argv[1]);out=pathlib.Path(__file__).resolve().parents[1]/'public/voice';out.mkdir(exist_ok=True)
js=(src/'espeak-ng.js').read_text(encoding='utf-8');data=(src/'espeak-ng.data').read_bytes()
i=js.index('loadPackage({files:[')+len('loadPackage({files:[');j=js.index('],remote_package_size:',i);k=js.index('}',j)
keep=re.compile(r'espeak-ng-data/(phondata|phontab|phonindex|intonations|(am|ar|bn|ur|en)_dict|lang/(gmw/en|sem/(am|ar)|inc/(bn|ur)))$')
new,parts,n=[],[],0
for name,a,b in re.findall(r'\{filename:"([^"]+)",start:(\d+),end:(\d+)\}',js[i:j]):
    if keep.search(name):d=data[int(a):int(b)];parts.append(d);new.append(f'{{filename:"{name}",start:{n},end:{n+len(d)}}}');n+=len(d);print(name,len(d))
js=js[:i]+','.join(new)+f'],remote_package_size:{n}'+js[k:]
(out/'espeak-ng.js').write_text(js,encoding='utf-8');(out/'espeak-ng.data').write_bytes(b''.join(parts));(out/'COPYING').write_text((src/'COPYING').read_text())
(out/'README.md').write_text('eSpeak NG (GPL-3.0, see COPYING), from the npm package @echogarden/espeak-ng-emscripten 0.3.5, source https://github.com/echogarden-project/espeak-ng . Reduced by tools/voice.py to the languages ar, en, ur, bn and am. It runs as a separate program that the app asks for sound.\n')
print('total',n)
