from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content('<script>Object.defineProperty(window,"localStorage",{value:{getItem:k=>window["ls_"+k]??null,setItem:(k,v)=>window["ls_"+k]=String(v),removeItem:k=>delete window["ls_"+k]}})</script>'+Path(__file__).with_name('index.html').read_text())
 page.evaluate('tab("s");$("poem").value="كلام جديد خاص\\nصاحب ضمير";analyze()')
 assert page.locator('#phrase31').is_visible();print('PASS phrase panel')
 page.evaluate('$("pattern31").value="--u-";$("rhyme31").value="aam";$("save31").click()')
 for expr in ['songRead27("كلام جديد خاص").pattern==="--u-"','songRead27("كلام جديد خاص").rhyme==="aam"','JSON.parse(backup21().data.naghamPhrase31)["كلام جديد خاص"][0]==="--u-"','JSON.parse(merge21({format:"nagham-full",data:{naghamPhrase31:JSON.stringify({"كلام جديد خاص":["u","x"],"عبارة أخرى":["-","y"]})}}).naghamPhrase31)["كلام جديد خاص"][0]==="--u-"','JSON.parse(merge21({format:"nagham-full",data:{naghamPhrase31:JSON.stringify({"عبارة أخرى":["-","y"]})}}).naghamPhrase31)["عبارة أخرى"][0]==="-"']:
  assert page.evaluate(expr),expr;print('PASS',expr)
 page.evaluate('$("pattern31").value="xyz";$("save31").click()');assert 'صالح' in page.locator('#msg31').inner_text();print('PASS invalid pattern rejected')
 page.evaluate('$("del31").click()');assert page.evaluate('!Object.hasOwn(phrases31,"كلام جديد خاص")');print('PASS remove override')
 assert not errors,errors;print('PASS no page errors');b.close()
