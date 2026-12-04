from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 html=Path(__file__).with_name('index.html').read_text();prefix='<script>Object.defineProperty(window,"localStorage",{value:{getItem:k=>window["ls_"+k]??null,setItem:(k,v)=>window["ls_"+k]=String(v),removeItem:k=>delete window["ls_"+k]}})</script>';page.set_content(prefix+html)
 checks={'short and long':'syllables38("ka.laam").pattern==="u-"','rhyme':'syllables38("ka.laam").rhyme==="aam"','closed syllable':'syllables38("mis").pattern==="-"','invalid':'!!syllables38("xyz").error','empty':'!!syllables38("").error','same reference rejected':'repair37("ممكن فقير","ممكن فقير").items.length===0','unknown rejected':'repair37("كلمة مجهولة","ممكن فقير").items.length===0','two substitutions positive':'''(()=>{const saved=phrases31;try{phrases31={...saved,[key31('شوق زعل')]:['uu','a'],[key31('مش بالكلام')]:['--','a'],[key31('حنين وجع')]:['--','a']};return repair37('شوق زعل','مش بالكلام').items.some(x=>x.text==='حنين وجع'&&x.d===0)}finally{phrases31=saved}})()''','previous scanner':'auditSelfTests().every(x=>x.ok)'}
 for n,c in checks.items(): assert page.evaluate(c),n;print('PASS',n)
 page.evaluate('tab("s");$("poem").value="كلام جميل";analyze();$("phon38").value="ka.laam";render38();$("use38").click()');assert page.locator('#pattern31').input_value()=='u-';assert page.locator('#rhyme31').input_value()=='aam';print('PASS UI transfer')
 assert not errors,errors;print('PASS no page errors');b.close()
