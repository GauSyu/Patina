// Local rendering tests. Requires Playwright and Chromium. No web server.
const assert = require('node:assert/strict')
const path = require('node:path')
const {pathToFileURL} = require('node:url')
const fs = require('node:fs')
const os = require('node:os')
const {chromium} = require('playwright')
const root = path.resolve(__dirname, '..')
const palette = require('../figures/patina.json')
const url = name => pathToFileURL(path.join(root, name)).href
const link = id => '<a href="#end" id="'+id+'">Link</a>'

function fixture(kind, mode) {
  const modular = kind === 'module'
  const styles = [modular ? 'colors.css' : 'patina.css','markdown.css']
  const props = modular ? 'class="patina"' : 'data-patina="'+kind+'" data-mode="'+mode+'"'
  return '<!doctype html><html data-mode="'+mode+'"><meta charset="utf-8">'+
    styles.map(s=>'<link rel="stylesheet" href="'+url('web/'+s)+'">').join('')+
    '<style>:where(a){color:rgb(41,92,149)}body{margin:0;padding:12px}#host{color:rgb(80,80,80)}#host a{font-size:17px}</style>'+
    '<body><section id="host">'+link('hostLink')+'</section><main '+props+'>'+
    '<p>'+link('pageLink')+'</p><h1>Title</h1><figcaption>Caption</figcaption><footer>Footer</footer>'+
    '<aside>'+link('asideLink')+' <b class="accent">Accent</b></aside>'+
    '<div class="wash">'+link('washLink')+'<div class="plate">'+link('plateLink')+'</div></div>'+
    '<div class="field" style="background:var(--patina-family-copper-field)">'+link('fieldLink')+'</div>'+
    '<article class="patina-md" data-view="sheet"><ul><li><strong>'+link('sheetLink')+
    '</strong><ul><li>Item</li></ul></li></ul><pre>'+link('preLink')+'</pre></article>'+
    '<article class="patina-md" data-view="mindmap"><h2>'+link('mapLink')+'</h2><ul><li>Item</li></ul></article>'+
    '<select id="end"><option>A</option></select></main></body></html>'
}

async function run(){
  const browser = await chromium.launch({headless:true, executablePath:process.env.CHROMIUM_PATH || undefined,
                                         args:['--disable-background-networking']})
  const dir = fs.mkdtempSync(path.join(os.tmpdir(),'patina-check-'))
  const test = path.join(dir,'index.html')
  try {
    const context = await browser.newContext({offline:true})
    const p = await context.newPage()
    p.setDefaultTimeout(5000)
    const errors = []
    p.on('pageerror', e=>errors.push(e.message))
    p.on('requestfailed', r=>errors.push(r.url()))
    const get = (selector, property='color')=>p.locator(selector).first().evaluate((el,key)=>{
      const value = getComputedStyle(el)[key]
      if(!/^rgb\(/.test(value)) return value
      return '#'+value.match(/\d+/g).map(n=>(+n).toString(16).padStart(2,'0')).join('').toUpperCase()
    },property)
    // Compare a custom host before and after opting into tokens only.
    // The host deliberately uses a different colour scheme from the palette.
    for(const mode of ['light','dark']){
      const t=mode==='dark'?palette.night:palette.identity
      const host=mode==='dark'?'light':'dark'
      await p.emulateMedia({colorScheme:host})
      const html=fixture('',mode).replace('<style>', '<style>:where(main){background:#DDD9C9;color:#40372F;color-scheme:'+host+';font:18px serif}:where(main h1){color:#164C57}:where(main .wash){background:#CACCAC}')
      fs.writeFileSync(test,html)
      await p.goto(pathToFileURL(test).href)
      const set=kind=>p.locator('main').evaluate((el,k)=>el.dataset.patina=k,kind)
      const look=()=>p.evaluate(()=>['main','h1','aside','figcaption','.wash','.plate','select','#pageLink'].map(sel=>{
        const s=getComputedStyle(document.querySelector(sel))
        return [s.color,s.backgroundColor,s.colorScheme,s.font,s.borderColor,s.textDecorationLine]
      }))
      const before=await look()
      const originalLink=await get('#pageLink')
      await set('color')
      assert.deepEqual(await look(),before)
      const token=(sel,name)=>p.locator(sel).first().evaluate((e,n)=>getComputedStyle(e).getPropertyValue('--patina-'+n).trim(),name)
      for(const [sel,key] of [['main','primary'],['.wash','field-primary'],['.plate','primary']])
        assert.equal(await token(sel,'primary'),t[key])
      assert.equal(await token('main','peer-violet'), t['peer-violet'])
      assert.equal(await token('#host','primary'),'')
      await set('color links')
      assert.deepEqual((await look()).slice(0,-1),before.slice(0,-1))
      assert.equal(await get('#pageLink'),t.reference)
      assert.equal(await get('#washLink'),t['field-reference'])
      assert.equal(await get('#plateLink'),t.reference)
      await set('theme')
      assert.equal(await get('main','backgroundColor'),t.paper)
      assert.equal(await get('h1'),t.primary)
      assert.equal(await get('main','fontSize'),'18px')
      await p.locator('main').evaluate(el=>el.dataset.patinaWithout='links')
      assert.equal(await get('#pageLink'),originalLink)
      await p.locator('main').evaluate(el=>el.dataset.patinaWithout='color links')
      assert.deepEqual(await look(),before)
    }
    console.log('Host styles, scoped variables, links and colour themes verified.')
    let cases=0, layouts=0
    for(const mode of ['light','dark']){
      const t = mode==='dark' ? palette.night : palette.identity
      // A manual setting must override the system preference.
      await p.emulateMedia({colorScheme:mode==='dark'?'light':'dark'})
      for(const kind of ['module','reading','projection','theme','color','links','optout']){
        const html=kind==='optout'?fixture('reading',mode).replace('<main ', '<main data-patina-without="links" '):fixture(kind,mode)
        fs.writeFileSync(test,html)
        await p.mouse.move(0,0)
        await p.goto(pathToFileURL(test).href)
        assert.equal(await get('#hostLink','fontSize'),'17px')
        assert.notEqual(await get('#hostLink'),t.reference)
        if(kind==='color'||kind==='optout'){
          assert.equal(await get('#pageLink'),await get('#hostLink'))
          continue
        }
        if(kind==='links'){
          await p.locator('main').evaluate((e,m)=>{e.style.colorScheme=m},mode)
          assert.equal(await get('main','backgroundColor'),'rgba(0, 0, 0, 0)')
          assert.equal(await get('#pageLink'),t.reference)
          await p.locator('#pageLink').hover()
          assert.equal(await get('#pageLink'),t.target)
          continue
        }
        for(const [selector,key] of [['h1','primary'],['figcaption','muted'],['footer','muted'],['main','ink']]){
          assert.equal(await get(selector),t[key],selector)
        }
        assert.equal(await get('main','backgroundColor'),t.paper)
        assert.equal(await get('.wash','backgroundColor'),t.wash)
        assert.equal(await get('aside','backgroundColor'),kind==='theme'?'rgba(0, 0, 0, 0)':t.wash)
        assert.equal(await get('aside .accent'),t[kind==='theme'?'accent':'field-accent'])
        assert.equal(await get('select','borderTopColor'),t.line)
        assert.equal(await get('.plate','backgroundColor'),t.paper)
        for(const size of [390,960]){
          await p.setViewportSize({width:size,height:800})
          for(const k of ['page','aside','wash','field','sheet','pre','map','plate']){
            const sel='#'+k+'Link'
            const paper=k==='page'||k==='plate'||(k==='aside'&&kind==='theme')|| (k==='map'&&size<500)
            const solid=k==='map'&&size>500
            const role=name=>t[solid?'family-petrol-on-solid':(paper?'':'field-')+name]
            await p.mouse.move(0,0)
            await p.locator(sel).evaluate(e=>e.blur())
            assert.equal(await get(sel),role('reference'),kind+mode+sel)
            assert.equal(await get(sel,'textDecorationLine'),'underline')
            await p.locator(sel).hover()
            assert.equal(await get(sel),role('target'),kind+mode+sel+' hover')
            await p.mouse.move(0,0)
            await p.keyboard.press('Tab')
            await p.locator(sel).focus()
            assert.equal(await get(sel),role('target'),kind+mode+sel+' focus')
            assert.notEqual(await get(sel,'outlineStyle'),'none')
            cases++
          }
        }
      }
    }
    // A reset applied after the library must not hide full reading links.
    // Single-role exports must keep the host's decorations and navigation.
    let resetCases=0, printCases=0
    for (const kind of ['reading','projection','module','theme','color links','links','optout']){
      for(const mode of ['light','dark']){
        const full=['reading','projection','module'].includes(kind)
        let html=fixture(kind==='optout'?'reading':kind,mode)
        if(kind==='module') html=html.replace('<style>', '<link rel="stylesheet" href="'+url('web/layout.css')+'"><style>')
        if(kind==='optout') html=html.replace('<main ', '<main data-patina-without="links" ')
        html=html.replace('</main>','<nav>'+link('navLink')+'</nav><button aria-pressed="true">Active</button></main>')
        fs.writeFileSync(test,html)
        await p.goto(pathToFileURL(test).href)
        await p.addStyleTag({content:'a[href] {text-decoration:none}'})
        for(const id of ['page','wash','field','sheet','plate','aside']){
          assert.equal(await get('#'+id+'Link','textDecorationLine'),full?'underline':'none',kind+':'+id)
          resetCases++
        }
        assert.equal(await get('#navLink','textDecorationLine'),'none')
        assert.equal(await get('#hostLink','textDecorationLine'),'none')
        if(full){
          const theme=mode==='dark'?palette.night:palette.identity
          assert.equal(await get('button','backgroundColor'),theme['family-petrol'])
          assert.equal(await get('button'),theme['family-petrol-on-solid'])
          await p.emulateMedia({media:'print',colorScheme:'dark'})
          assert.equal(await get('main','backgroundColor'),palette.identity.paper)
          assert.equal(await get('.wash','backgroundColor'),palette.identity.wash)
          assert.equal(await get('#washLink'),palette.identity['field-reference'])
          await p.emulateMedia({media:'screen',colorScheme:'dark'})
          printCases++
        }
      }
    }
    console.log(resetCases+' link reset cases and '+printCases+' print fallbacks verified.')
    const files=fs.readdirSync(root,{recursive:true}).filter(f=>f.endsWith('.html')&&!f.split(path.sep).includes('node_modules'))
    for(const width of [320,390,1152]) for(const colorScheme of ['light','dark']){
      await p.setViewportSize({width,height:820})
      await p.emulateMedia({colorScheme})
      for(const file of files){
        await p.goto(url(file))
        await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))})
        if(file.endsWith('palette.html')){
          assert.equal(await p.locator('button.chip').count(),Object.keys(palette.swatches).length)
          await p.locator('#lev').selectOption('peers')
          assert.equal(await p.locator('#matrix thead th').count(),7)
          await p.locator('#reset').click()
        }
        if(file.endsWith('scales.html')){
          for(const surface of ['night','day']){
            await p.locator('#surface').selectOption(surface)
            for(const view of ['gray','protan','deuter','tritan','normal']) await p.locator('#mode').selectOption(view)
            const ink=surface==='night'?palette.night:palette.identity
            const actual=await p.locator('#cyclic canvas').first().evaluate(c=>{
              const ctx=c.getContext('2d')
              const hex=(x,y)=>'#'+[...ctx.getImageData(x,y,1,1).data].slice(0,3).map(i=>i.toString(16).padStart(2,'0')).join('').toUpperCase()
              return [hex(0,0),hex(323,260),hex(316,260)]
            })
            assert.deepEqual(actual,[ink.paper,ink.missing,surface==='night'?ink.ink:ink.paper])
          }
          await p.locator('#pos').evaluate(e=>{e.value=256;e.dispatchEvent(new Event('input'))})
          assert.match(await p.locator('#cyclic code').textContent(),new RegExp(palette.scales.cyclic[0]))
        }
        if(await p.locator('#language').count()){
          const cards=p.locator('#peer-list .cell')
          for(const [surface,roles] of [['light',palette.identity],['dark',palette.night]]){
            await p.locator('#'+surface).click()
            for(let n=2;n<=6;n++){
              await p.locator('#peer-count').selectOption(String(n))
              const actual=await cards.evaluateAll(items=>items.map(el=>[
                el.querySelector('[data-hex] code').textContent,
                el.querySelector('.route .stroke line').getAttribute('stroke-dasharray')]))
              assert.deepEqual(actual,palette.peers.slice(0,n).map(f=>[roles['peer-'+f],null]))
            }
          }
          // C and E retain their identities when A, B, D and F are hidden.
          const picks=p.locator('#peer-choices input')
          for (const i of [0,1,3,5]) await picks.nth(i).uncheck()
          for (const [button,roles] of [['light',palette.identity],['dark',palette.night]]){
            await p.locator('#'+button).click()
            await p.locator('#language').click()
            assert.deepEqual(await cards.locator('.route > span:first-child').allTextContents(),['C','E'])
            assert.deepEqual(await cards.locator('[data-hex] code').allTextContents(),
                             [roles['peer-violet'],roles['peer-teal']])
            assert.equal(await cards.locator('.stroke .s2,.stroke .s4').count(),2)
          }
          await p.locator('#peer-count').selectOption('2')
          assert.deepEqual(await cards.locator('.route > span:first-child').allTextContents(),['A','B'])
          await p.locator('#peer-count').selectOption('6')
          await p.locator('#'+colorScheme).click()
          await p.locator('#language').click()
          await p.locator('#mono').click()
          assert.equal(await p.locator('.route .stroke line').count(),6)
          await p.locator('#language').click()
        }
        for(const zoom of [100,200]){
          const spill=await p.evaluate(async z=>{
            document.documentElement.style.fontSize=z+'%'
            await new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(done)))
            return document.documentElement.scrollWidth-innerWidth
          },zoom)
          assert.ok(spill<=1,[file,width,colorScheme,zoom,spill].join(' '))
          layouts++
        }
      }
    }
    assert.deepEqual(errors,[])
    console.log(cases+' link contexts, '+layouts+' responsive layouts verified.')
  } finally {
    await browser.close()
    if(fs.existsSync(test))fs.unlinkSync(test)
    fs.rmdirSync(dir)
  }
}
run().catch(e=>{console.error(e);process.exitCode=1})
