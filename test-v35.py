from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 html=Path(__file__).with_name('index.html').read_text();prefix='<script>Object.defineProperty(window,"localStorage",{value:{getItem:k=>window["ls_"+k]??null,setItem:(k,v)=>window["ls_"+k]=String(v),removeItem:k=>delete window["ls_"+k]}})</script>';page.set_content(prefix+html)
 checks={
 'earlier scanner tests':'auditSelfTests().every(x=>x.ok)',
 'all meter options':'$("meter35").options.length===16',
 'known positive improvement':'repair35("فِي قَلْبِي شَوْقُ","الهزج","written").items.some(x=>x.word==="حَنِينُ"&&x.before===3&&x.d===2)',
 'only strict improvements':'repair35("فِي قَلْبِي شَوْقُ","الهزج","written").items.every(x=>x.d<x.before)',
 'reject unvocalized text':'repair35("في قلبي شوق","الهزج","written").items.length===0',
 'reject unknown rhyme':'repair35("فِي قَلْبِي شَوْقُ","الهزج","written","سلام").items.length===0',
 'enforce rhyme':'repair35("فِي قَلْبِي شَوْقُ","الهزج","written","شَوْقُ").items.every(x=>compareRhyme25(x.text,"شَوْقُ")===true)',
 'reject invalid meter':'repair35("فِي قَلْبِي شَوْقُ","x","written").items.length===0',
 'do not modify matching line':'repair35("قِفَا نَبْكِ مِنْ ذِكْرَى حَبِيبٍ وَمَنْزِلِ","الطويل","extend").items.length===0',
 'semantic dictionary regression':'semantic33("شوق","فصيح").some(g=>g.words.includes("حنين"))',
 'Egyptian repair unknown input guard':'repair34("كلمة مجهولة","مش بالكلام","").items.length===0',
 }
 for name,c in checks.items(): assert page.evaluate(c),name;print('PASS',name)
 page.evaluate('tab("f");$("poem").value="فِي قَلْبِي شَوْقُ";analyze();$("line35").value="فِي قَلْبِي شَوْقُ";$("meter35").value="الهزج";endingSelect.value="written";$("run35").click()')
 assert 'حَنِينُ' in page.locator('#out35').inner_text();print('PASS result UI')
 page.locator('#out35 button').filter(has_text='اعتماد في القصيدة').first.click();assert 'شَوْقُ' not in page.locator('#poem').input_value();print('PASS apply')
 page.evaluate('$("repairUndo").click()');assert page.locator('#poem').input_value()=='فِي قَلْبِي شَوْقُ';print('PASS undo')
 page.evaluate('tab("s")');assert page.evaluate('panel35.classList.contains("hidden")');print('PASS visibility')
 assert not errors,errors;print('PASS no page errors');b.close()
