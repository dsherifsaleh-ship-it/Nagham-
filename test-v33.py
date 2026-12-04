from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 html=Path(__file__).with_name('index.html').read_text();prefix='<script>Object.defineProperty(window,"localStorage",{value:{getItem:k=>window["ls_"+k]??null,setItem:(k,v)=>window["ls_"+k]=String(v),removeItem:k=>delete window["ls_"+k]}})</script>';page.set_content(prefix+html);page.evaluate('tab("r")')
 checks=['groups33.length===44','semantic33("شوق","فصيح").some(g=>g.words.includes("حنين"))','semantic33("زعل","مصري").some(g=>g.words.includes("وجع"))','semantic33("زعل","فصيح").length===0','semantic33("شوق","فصيح","ين")[0].words.join("")==="حنين"','allWords32().includes("دجنة")','auditSelfTests().every(x=>x.ok)']
 for c in checks: assert page.evaluate(c),c;print('PASS',c)
 page.evaluate('$("semWord33").value="شوق";renderSem33()');assert 'حنين' in page.locator('#semResults33').inner_text();print('PASS semantic UI')
 page.evaluate('$("rword").value="سلام";$("r19kind").value="rawi";show19()');assert page.evaluate('$("r19results").children.length<=80');print('PASS pagination')
 page.evaluate('$("lexText32").value="زبرقان";$("lexAdd32").click()');assert page.evaluate('JSON.parse(localStorage.getItem("naghamWords")).includes("زبرقان")');print('PASS mock storage')
 print('unique written words',page.evaluate('new Set(allWords32().map(written19).filter(Boolean)).size'));assert not errors,errors;print('PASS no page errors');b.close()
