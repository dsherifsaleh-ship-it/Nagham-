from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content('<script>Object.defineProperty(window,"localStorage",{value:{getItem:k=>window["ls_"+k]??null,setItem:(k,v)=>window["ls_"+k]=String(v),removeItem:k=>delete window["ls_"+k]}})</script>'+Path(__file__).with_name('index.html').read_text())
 tests=["auditSelfTests().every(t=>t.ok)","context29('أ\\nب\\nج\\nد\\nهـ',4,'all',true,0).reference==='هـ'","context29('أ\\nب',2,'all',true,0).reference===''","context29('أ\\nب',2,'all',true,0,'ج').reference==='ج'","aiParse(JSON.stringify({suggestions:[{text:'صاحب ضمير'},{text:'صَاحب ضمير'}]})).length===1"]
 for e in tests: assert page.evaluate(e),e;print('PASS',e)
 page.evaluate('tab("s");$("poem").value="ممكن فقير\\nصاحب ضمير";analyze();prepare30()');assert page.locator('#prompt30').input_value();print('PASS request preparation')
 page.evaluate('$("reply30").value=JSON.stringify({suggestions:[{text:"ألفين أمير",reason:"اختبار"}]});$("review30").click()');assert 'ألفين أمير' in page.locator('#aiResults').inner_text();print('PASS import and review')
 page.evaluate('$("poem").value+="\\nمش بالكلام";$("review30").click()');assert 'تغير' in page.locator('#status30').inner_text();print('PASS stale response rejected')
 assert not errors,errors;print('PASS no page errors');b.close()
