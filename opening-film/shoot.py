import http.server,threading,subprocess,sys,os
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D);os.makedirs('frames',exist_ok=True);jobs=sys.argv[1:];left=len(jobs);ev=threading.Event()
class H(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a):pass
    def do_POST(s):
        global left
        b=s.rfile.read(int(s.headers.get('Content-Length',0)))
        if s.path.startswith('/s/'): open(f'frames/{s.path[3:]}.jpg','wb').write(b)
        else:
            if s.path=='/err': print(b.decode())
            left-=1
            if left<=0: ev.set()
        s.send_response(204);s.send_header('Content-Length','0');s.end_headers()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
ps=[subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--mute-audio',f'--user-data-dir={D}/u/r{i}',f'http://127.0.0.1:{srv.server_port}/film.html?f={j}'],stderr=subprocess.DEVNULL) for i,j in enumerate(jobs)]
print('done' if ev.wait(240) else 'TIMEOUT',len(os.listdir('frames')));[p.terminate() for p in ps]
