import csv, json, time, subprocess, sys, tempfile
from pathlib import Path
from urllib.parse import urljoin
from bs4 import BeautifulSoup

first = 'https://www.99acres.com/search/property/buy/pune?city=19&keyword=Pune&preference=S&res_com=R'
base = 'https://www.99acres.com/property-in-pune-ffid-page-'
folder = Path('pune_pages')
folder.mkdir(exist_ok=True)

def parse(path,n):
    soup=BeautifulSoup(path.read_bytes(),'html.parser')
    marker='window.__initialData__='
    script=next((s.text for s in soup.select('script') if marker in s.text),None)
    if not script:
        raise ValueError(f'No listing data on page {n}: {soup.title}')
    data=json.JSONDecoder().raw_decode(script.split(marker,1)[1].strip())[0]
    actual=data['srp']['filters'].get('page')
    if n>1 and str(actual)!=str(n): raise ValueError(f'Expected page {n}, received {actual}')
    items=data['srp']['pageData']['properties']
    if not items or any(str(x.get('PAGE') or x.get('page') or n)!=str(n) for x in items):
        raise ValueError(f'Unexpected results on page {n}')
    more=any(urljoin(first,a['href']).split('?')[0]in (base+str(n+1),first+'&page='+str(n+1)) or a['href']==f'null-page-{n+1}' for a in soup.select('a[href]'))
    result=dict(items=items,more=more)
    if n>=71: result['url']=first+f'&page={n}'
    return result

def export():
    seen=set()
    rows=[]
    files=sorted(folder.glob('*.json'), key=lambda f:int(f.stem))
    files+=sorted(Path('pune_categories').glob('*/*.json'),key=lambda f:(int(f.stem),f.parent.name))
    for file in files:
        batch=json.loads(file.read_text())
        for x in batch['items']:
            pid=x.get('PROP_ID') or x.get('projectUnitId')
            kind='property' if x.get('PROP_ID') else 'project' if x.get('projectUnitId') else 'other'
            if pid and (kind,pid) in seen: continue
            seen.add((kind,pid))
            price=x.get('price') or {}
            if not isinstance(price,dict): price={}
            link=x.get('PROP_DETAILS_URL') or x.get('landingPageRelativeUrl')
            row=dict(source_page=file.stem,record_type=kind,record_id=pid,title=x.get('PROP_HEADING') or x.get('heading'),details=x.get('subHeading') or x.get('PROP_NAME'),price_low=x.get('MIN_PRICE') or price.get('min'),price_high=x.get('MAX_PRICE') or price.get('max'),url=urljoin('https://www.99acres.com/',link) if link else '')
            row.update({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in x.items()})
            if Path('pune_categories').exists() or (folder/'71.json').exists():
                row['source_url']=batch.get('url',first if file.stem=='1' else base+file.stem)
            rows.append(row)
    if rows:
        target='pune_99acres_expanded.csv' if Path('pune_categories').exists() or (folder/'71.json').exists() else 'pune_99acres_raw.csv'
        tmp=Path(target+'.tmp')
        with tmp.open('w',encoding='utf-8-sig',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for row in rows for k in row)))
            writer.writeheader()
            writer.writerows(rows)
        tmp.replace(target)
        print(len(rows),'unique records',flush=True)

def wait_for_verification(window):
    script=f'''tell application "Google Chrome"
        set t to active tab of window id {int(window)}
        repeat 180 times
            if URL of t does not start with "https://www.99acres.com/load/verifycaptcha" then exit repeat
            delay 3
        end repeat
        if URL of t starts with "https://www.99acres.com/load/verifycaptcha" then error "Manual verification required"
        delay 2
    end tell'''
    subprocess.run(['osascript','-e',script],check=True,timeout=560)

def run(window):
    with tempfile.TemporaryDirectory() as tmp:
        wait_for_verification(window)
        n=1
        while True:
            dest=folder/f'{n}.json'
            if dest.exists():
                data=json.loads(dest.read_text())
            else:
                path=Path(f'/private/tmp/estate99_p{n}.html') if n<=2 else Path(tmp)/f'{n}.html'
                if not path.exists():
                    url=first if n==1 else first+f'&page={n}'
                    script=f'''tell application "Google Chrome"
                    set t to active tab of window id {int(window)}
                    if URL of t does not start with "{first}&page=" and URL of t is not "about:blank" and URL of t is not "{first}" and URL of t is not "https://www.99acres.com/search/property/buy/pune" then error "Window changed"
                    set URL of t to "{url}"
                    delay 4
                    repeat 30 times
                        if not loading of t then exit repeat
                        delay 1
                    end repeat
                    if URL of t starts with "https://www.99acres.com/load/verifycaptcha" then return "captcha"
                    if URL of t does not start with "{url}" then error "Redirected"
                    if title of t contains "Page is gone" then error "99acres reports this page is gone"
                    save t in POSIX file "{path}" as "only html"
                    end tell'''
                    result=subprocess.run(['osascript','-e',script],capture_output=True,text=True,timeout=45)
                    if result.returncode: raise RuntimeError(result.stderr)
                    if result.stdout.strip()=='captcha':
                        export()
                        print('Manual verification needed for page',n,flush=True)
                        wait_for_verification(window)
                        continue
                    for _ in range(40):
                        time.sleep(.25)
                        if path.exists() and path.stat().st_size: break
                if not path.exists(): raise RuntimeError(f"Chrome could not save page {n}")
                data=parse(path,n)
                stage=dest.with_suffix('.tmp')
                stage.write_text(json.dumps(data,ensure_ascii=False))
                stage.replace(dest)
                print('Saved page',n,flush=True)
                if n%10==0: export()
            if not data['more']:
                print('No next link',n)
                break
            n+=1

if __name__=='__main__':
    try: run(sys.argv[1])
    except (RuntimeError, ValueError, subprocess.SubprocessError) as exc:
        print("Collection stopped. Saved pages retained.",exc)
        sys.exit(1)
    finally: export()
