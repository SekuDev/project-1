from playwright.sync_api import sync_playwright
from pathlib import Path
import subprocess, time, json, os
root=Path(__file__).resolve().parent.parent
out=Path(os.environ.get('PITAKA_TEST_OUTPUT',str(root/'tests'/'browser-output')));out.mkdir(parents=True,exist_ok=True)
server=subprocess.Popen(['python','-m','http.server','8765','--bind','127.0.0.1','--directory',str(root)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 time.sleep(.7)
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
  context=browser.new_context(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True,accept_downloads=True)
  # Emulate installed display context for app regression only; not an installation test.
  context.add_init_script("Object.defineProperty(navigator,'standalone',{value:true,configurable:true})")
  page=context.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto('http://127.0.0.1:8765/');page.wait_for_selector('#app:not([hidden])');page.get_by_role('button',name='Explore with demo data').click();page.wait_for_selector('.hero .balance')
  page.screenshot(path=str(out/'mobile.png'),full_page=True)
  def act(action):page.locator(f'#view [data-action="{action}"], #bottom [data-action="{action}"], #header [data-action="{action}"]').first.click()
  def go(name):page.evaluate(f"document.querySelector('#side [data-action=\"go:{name}\"]').click()")
  for name in ['money','transactions','wealth','budgets','goals','bills','debts','insights','future','academy','more','settings','twin','cashplan']:
   go(name);page.wait_for_timeout(40);assert 'Unable to display' not in page.locator('#view').inner_text(),name; assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),f'overflow {name}'
  go('twin');page.locator('#f-volatility').fill('12');page.locator('#twinform button[type=submit]').click();assert not page.locator('#twinform .error').inner_text();act('saveTwin');page.wait_for_selector('[data-action^="loadTwin:"]');go('cashplan');page.locator('#f-daily').fill('500');page.locator('#cashform button[type=submit]').click();assert page.locator('#cashresult tbody tr').count()==61
  go('future')
  for k in ['projection','time','universes','cost','stress','allocation','loan','business','ph']:
   act('tool:'+k);page.locator('#toolform button[type=submit]').click();assert not page.locator('#toolerror').inner_text(),k;assert 'Unable to display' not in page.locator('#view').inner_text(),k
  act('tool:universes');act('saveScenario');page.wait_for_selector('#view [data-action^="del:scenarios:"]');
  go('money');act('new:account');page.locator('#f-name').fill('Test bank');page.locator('#f-type').select_option('bank');page.locator('#f-opening').fill('1000.25');page.locator('#dialogform button[type=submit]').click();page.wait_for_selector('#modal[hidden]');assert 'Test bank' in page.locator('#view').inner_text()
  act('new:transaction');page.locator('#f-amount').fill('25.50');page.locator('#f-description').fill('Test expense');page.locator('#f-from').select_option(label='Test bank');page.locator('#dialogform button[type=submit]').click();page.wait_for_selector('#modal[hidden]');assert '974.75' in page.locator('#view').inner_text()
  go('transactions');page.locator('#search').fill('Test expense');assert 'Test expense' in page.locator('#txlist').inner_text();assert page.locator('#txlist .listrow').count()==1
  go('goals');act('new:goals');page.locator('#f-name').fill('New target');page.locator('#f-target').fill('10000');page.locator('#f-saved').fill('2000');page.locator('#dialogform button[type=submit]').click();page.wait_for_selector('#modal[hidden]');assert 'New target' in page.locator('#view').inner_text()
  go('academy');act('lesson:ledger');page.locator('[data-action="answer:ledger:1"]').click();page.wait_for_selector('#lessonfeedback .positive');page.locator('#modal [data-action="close"]').click()
  go('settings');page.locator('#theme').select_option('dark');page.wait_for_function("document.body.dataset.theme==='dark'");
  with page.expect_download() as dl:act('export:json')
  d=dl.value;d.save_as(str(out/'backup.json'));data=json.load(open(out/'backup.json'));assert any(x['name']=='Test bank' for x in data['accounts']);assert all(sum(p['amount'] for p in e['postings'])==0 for e in data['entries'])
  page.reload();page.wait_for_selector('#app:not([hidden])');go('money');assert 'Test bank' in page.locator('#view').inner_text();assert page.evaluate("document.body.dataset.theme")=='dark'
  page.evaluate('navigator.serviceWorker.ready');page.wait_for_function('!!navigator.serviceWorker.controller');context.set_offline(True);page.reload();page.wait_for_selector('#app:not([hidden])');go('money');assert 'Test bank' in page.locator('#view').inner_text();context.set_offline(False)
  go('home');page.screenshot(path=str(out/'dark.png'),full_page=True)
  page.set_viewport_size({'width':1440,'height':900});page.screenshot(path=str(out/'desktop.png'),full_page=True)
  assert not errors,errors
  print('PASS: 14 secondary routes, 9 calculators, scenario persistence, account creation, transaction ledger, search, goal creation, academy quiz, theme, backup, reload persistence, offline reload, responsive layouts; no browser exceptions.')
  browser.close()
finally:server.terminate()
