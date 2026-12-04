"""Private loopback-only optional AI server; no dependencies beyond Python."""
import os,json,urllib.request,urllib.error
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
class Handler(BaseHTTPRequestHandler):
 def reply(self,status,data,kind='application/json; charset=utf-8'):
  self.send_response(status);self.send_header('Content-Type',kind);self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.end_headers();self.wfile.write(data if isinstance(data,bytes) else json.dumps(data,ensure_ascii=False).encode())
 def do_GET(self):
  if self.path in ('/','/index.html'): self.reply(200,Path(__file__).with_name('index.html').read_bytes(),'text/html; charset=utf-8')
  else:self.reply(404,{'error':'not found'})
 def do_POST(self):
  if self.path!='/api/compose':return self.reply(404,{'error':'not found'})
  port=self.server.server_port
  if self.headers.get('Host') not in (f'127.0.0.1:{port}',f'localhost:{port}') or self.headers.get('Origin') not in (f'http://127.0.0.1:{port}',f'http://localhost:{port}'):return self.reply(403,{'error':'origin'})
  if self.headers.get_content_type()!='application/json':return self.reply(415,{'error':'json required'})
  try:
   n=int(self.headers.get('Content-Length','0'));assert 0<n<=100000
   prompt=json.loads(self.rfile.read(n))['prompt'];assert isinstance(prompt,str) and 0<len(prompt)<=20000
  except Exception:return self.reply(400,{'error':'invalid prompt'})
  key=os.environ.get('OPENAI_API_KEY');model=os.environ.get('OPENAI_MODEL')
  if not key or not model:return self.reply(503,{'error':'configure OPENAI_API_KEY and OPENAI_MODEL'})
  body={'model':model,'input':prompt,'store':False,'max_output_tokens':3000}
  req=urllib.request.Request('https://api.openai.com/v1/responses',data=json.dumps(body).encode(),headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
  try:
   with urllib.request.urlopen(req,timeout=90) as r: result=json.load(r)
   text=''.join(c.get('text','') for item in result.get('output',[]) if item.get('type')=='message' for c in item.get('content',[]) if c.get('type')=='output_text')
   if not text:raise ValueError('empty output')
   self.reply(200,{'text':text})
  except Exception:self.reply(502,{'error':'upstream request failed'})
if __name__=='__main__':
 print('Nagham: http://127.0.0.1:8765');HTTPServer(('127.0.0.1',8765),Handler).serve_forever()
