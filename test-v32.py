from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.route('http://nagham.test/',lambda route:route.fulfill(content_type='text/html',body=Path(__file__).with_name('index.html').read_text()))
 html=Path(__file__).with_name('index.html').read_text(); prefix='<script>Object.defineProperty(window,"localStorage",{value:{getItem:k=>window["ls_"+k]??null,setItem:(k,v)=>window["ls_"+k]=String(v),removeItem:k=>delete window["ls_"+k]}})</script>';page.set_content(prefix+html);page.evaluate('tab("r")')
 checks=['parseLex32("سَلَام، كلام كلام 123").words.length===2','parseLex32("123 hello").rejected.length===2','rhyme19("م","3").length===0','rhyme19("سلام","2").some(x=>x.w==="كلام")','auditSelfTests().every(x=>x.ok)']
 for c in checks: assert page.evaluate(c),c;print('PASS',c)
 page.evaluate('$("lexText32").value="زبرقان زبرقان 123";$("lexAdd32").click()');assert page.evaluate('custom.includes("زبرقان")');print('PASS import')
 page.evaluate('$("lexAdd32").click()');assert page.evaluate('custom.filter(x=>x==="زبرقان").length===1');print('PASS dedup')
 assert page.evaluate('JSON.parse(localStorage.getItem("naghamWords")).includes("زبرقان")');print('PASS mock storage')
 assert page.evaluate('rhyme19("زمان","2").some(x=>x.w==="زبرقان")');print('PASS searchable')
 page.evaluate('egyptCustom13["زبرقان"]=["--","aan"]');assert page.evaluate('rhyme19("زمان","egy").some(x=>x.w==="زبرقان")');print('PASS phonetic search')
 assert not errors,errors;print('PASS no page errors');b.close()
