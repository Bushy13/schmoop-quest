# Sprite Fusion API helper (stdlib only). Reads the key from ~/.config/spritefusion/key and never prints it.
#   python3 art_src/sf_client.py credits
#   python3 art_src/sf_client.py run <job.json> <outdir>
# A job file is the JSON body for POST /generate; "inputs" entries may use {"file": "path.png"}, which is
# turned into a data URL. Every event of the stream is saved to <outdir>/events.jsonl, every output image
# is downloaded to <outdir>/, and the asset ids are appended to spritefusion/newdogs/asset_ids.txt.
# A stream that drops before "completed" is NOT retried (it may already have been charged).
import base64, json, os, sys, urllib.request, urllib.error

API = 'https://www.spritefusion.com/api/v1'
HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, 'spritefusion', 'newdogs', 'asset_ids.txt')
KEY = open(os.path.expanduser('~/.config/spritefusion/key')).read().strip()
UA = 'schmoop-quest-art/1.0'

def req(path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(API + path, data=data, method='POST' if data else 'GET',
                               headers={'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json', 'User-Agent': UA,
                                        'Accept': 'text/event-stream' if data else 'application/json'})
    return urllib.request.urlopen(r, timeout=600)

def credits():
    return json.load(req('/credits'))['credits']

def inline(body):
    for inp in body.get('inputs', []):
        if 'file' in inp:
            inp['data_url'] = 'data:image/png;base64,' + base64.b64encode(open(inp.pop('file'), 'rb').read()).decode()
    return body

def urls_in(obj, found):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, str) and v.startswith('http') and ('.png' in v or 'image' in k.lower() or k == 'url'):
                found.append(v)
            else:
                urls_in(v, found)
    elif isinstance(obj, list):
        for v in obj:
            urls_in(v, found)
    return found

def download(u, path):
    r = urllib.request.Request(u, headers={'User-Agent': UA})
    open(path, 'wb').write(urllib.request.urlopen(r, timeout=120).read())

def fetch_tag(tag, outdir):
    """Downloads every saved asset carrying `tag` (free): for recovering outputs of a run that broke off."""
    os.makedirs(outdir, exist_ok=True)
    data = json.load(req('/assets?tags=' + tag + '&limit=100'))
    items = data.get('assets') or data.get('data') or data.get('items') or data
    for i, a in enumerate(items):
        if tag not in (a.get('tags') or []):
            continue
        path = os.path.join(outdir, f"out_{a.get('batchIndex', i):02d}.png")
        download(a['assetUrl'], path)
        open(LOG, 'a').write(f"{os.path.basename(outdir)} {os.path.basename(path)} {a['id']} {a['assetUrl']}\n")
        print('got', path)

def run(job, outdir):
    os.makedirs(outdir, exist_ok=True)
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    body = inline(json.load(open(job)))
    try:
        resp = req('/generate', body)
    except urllib.error.HTTPError as e:
        print('HTTP', e.code, e.read().decode()[:500]); sys.exit(1)
    done, n, event, buf = False, 0, None, []
    ev_log = open(os.path.join(outdir, 'events.jsonl'), 'a')
    for raw in resp:
        line = raw.decode().rstrip('\r\n')
        if line.startswith(':'):
            continue
        if line.startswith('event:'):
            event = line[6:].strip(); continue
        if line.startswith('data:'):
            buf.append(line[5:].strip()); continue
        if line == '' and buf:
            try:
                data = json.loads('\n'.join(buf))
            except ValueError:
                data = {'raw': '\n'.join(buf)}
            buf = []
            kind = event or data.get('type')
            ev_log.write(json.dumps({'event': kind, 'data': data}) + '\n'); ev_log.flush()
            if kind == 'output':
                for u in urls_in(data, []):
                    path = os.path.join(outdir, f'out_{n:02d}.png'); n += 1
                    download(u, path)
                    aid = (data.get('asset') or {}).get('id', '?')
                    open(LOG, 'a').write(f'{os.path.basename(outdir)} {os.path.basename(path)} {aid} {u}\n')
            elif kind == 'started':
                print('started, reserved', (data.get('credits') or {}).get('reserved'))
            elif kind == 'completed':
                done = True
            elif kind == 'error':
                print('ERROR', data)
            event = None
    print('outputs', n, 'completed' if done else 'STREAM ENDED WITHOUT completed: do not retry blindly')

if __name__ == '__main__':
    if sys.argv[1] == 'credits':
        print(credits())
    elif sys.argv[1] == 'fetch':
        fetch_tag(sys.argv[2], sys.argv[3])
    else:
        run(sys.argv[2], sys.argv[3])
