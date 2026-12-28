from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlsplit
import json
root=Path(__file__).resolve().parent
prefix=json.loads((root/'content.json').read_text()).get('basePath','').rstrip('/')
class Preview(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,directory=str(root/'dist'),**kwargs)
    def translate_path(self,path):
        if prefix and path.startswith(prefix+'/'):
            path=path[len(prefix):]
        return super().translate_path(path)
    def do_GET(self):
        if prefix and urlsplit(self.path).path in ('/',prefix):
            self.send_response(302)
            self.send_header('Location',prefix+'/')
            self.end_headers()
            return
        return super().do_GET()
print('Local: http://127.0.0.1:8765'+prefix+'/',flush=True)
ThreadingHTTPServer(('127.0.0.1',8765),Preview).serve_forever()
