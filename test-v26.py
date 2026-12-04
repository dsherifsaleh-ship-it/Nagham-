from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<script>Object.defineProperty(window,"localStorage",{value:{getItem:k=>window["ls_"+k]??null,setItem:(k,v)=>window["ls_"+k]=String(v),removeItem:k=>delete window["ls_"+k]}})</script>'+Path('index.html').read_text())
 for expr in ["editEvidence26('u-','u-').units.every(x=>x.join()==='match')", "editEvidence26('uu','u').units.every(x=>x.includes('match')&&x.includes('extra'))", "editEvidence26('u','-').units[0].join()==='replace'", "editEvidence26('u','uu').gaps.length===2", "auditSelfTests().every(t=>t.ok)"]:
  assert page.evaluate(expr),expr;print('PASS',expr)
 page.evaluate('tab("f");$("poem").value="قِفَا نَبْكِ مِنْ ذِكْرَى حَبِيبٍ وَمَنْزِلِ";analyze()');assert page.locator('#evidenceRows26 .ok').count()>0;print('PASS real verse display')
 page.evaluate('$("poem").value="كلام غير مشكول";analyze()');assert 'لا يمكن' in page.locator('#evidenceRows26').inner_text();print('PASS unknown pronunciation')
 page.evaluate('tab("s")');assert not page.locator('#evidence26').is_visible();print('PASS mode isolation');assert not errors,errors;print('PASS no page errors');b.close()
