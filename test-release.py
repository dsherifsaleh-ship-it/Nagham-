from playwright.sync_api import sync_playwright
from pathlib import Path
import subprocess,sys,time,urllib.request,os,json
root=Path(__file__).resolve().parent
proc=subprocess.Popen([sys.executable,str(root/'server.py')],env={**os.environ,'OPENAI_API_KEY':'','OPENAI_MODEL':''},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 for _ in range(40):
  try: urllib.request.urlopen('http://127.0.0.1:8765/',timeout=1);break
  except Exception:time.sleep(.1)
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content('<script>Object.defineProperty(window,"localStorage",{value:{getItem:k=>window["ls_"+k]??null,setItem:(k,v)=>window["ls_"+k]=String(v),removeItem:k=>delete window["ls_"+k]}})</script>'+(root/'index.html').read_text());page.evaluate('tab("s");$("poem").value="مش بالكلام\\nصاحب ضمير";$("poem").dispatchEvent(new Event("input"))')
  assert page.evaluate('songRead27("مش بالكلام").pattern==="--u-"');print('PASS simulated browser / known pronunciation')
  assert page.evaluate('Object.keys(phon39).length>=100');print('PASS pronunciation dictionary >=100 entries')
  assert page.evaluate('!songRead27("زغبرم زغبرم").pattern');print('PASS unknown pronunciation not guessed')
  assert 'مش بالكلام' in page.locator('#status39').inner_text();print('PASS live workspace')
  page.evaluate('$("title").value="اختبار حفظ";$("save").click()');assert page.evaluate('works().some(x=>x.title==="اختبار حفظ")');print('PASS simulated storage')
  req=urllib.request.Request('http://127.0.0.1:8765/api/compose',data=b'{"prompt":"test"}',headers={'Content-Type':'application/json','Origin':'http://127.0.0.1:8765'});
  try: urllib.request.urlopen(req);raise AssertionError('expected 503')
  except urllib.error.HTTPError as e: assert e.code==503
  print('PASS unconfigured AI service returns 503')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');print('PASS mobile viewport width')
  assert not errors,errors;print('PASS no page errors');b.close()
finally:proc.terminate();proc.wait()
