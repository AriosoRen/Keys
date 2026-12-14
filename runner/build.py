import json, pathlib, sys
here = pathlib.Path(__file__).parent
faces = json.load(open(sys.argv[1]))
src = (here / 'game.src.html').read_text()
(here / 'index.html').write_text(src.replace('__FACES__', json.dumps(faces)))
