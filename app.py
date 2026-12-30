import os, sqlite3, secrets, time
from pathlib import Path
from flask import Flask, request, jsonify, session, redirect, render_template_string, send_file, abort
from werkzeug.security import check_password_hash

app=Flask(__name__, static_folder=None)
app.config.update(SECRET_KEY=os.environ['SESSION_SECRET'], SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SECURE=True, SESSION_COOKIE_SAMESITE='Strict', MAX_CONTENT_LENGTH=16384)
PASSWORD_HASH=os.environ['ADMIN_PASSWORD_HASH']
DB=Path(os.environ.get('DATABASE_PATH','/data/messages.sqlite3'))
DB.parent.mkdir(parents=True,exist_ok=True)
def connect():
    db=sqlite3.connect(DB,timeout=10)
    db.row_factory=sqlite3.Row
    return db
with connect() as db:
    db.execute('CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, name TEXT NOT NULL, message TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP)')
    db.execute('CREATE TABLE IF NOT EXISTS limits (key TEXT PRIMARY KEY, last REAL NOT NULL)')
def limited(key, seconds):
    with connect() as db:
        db.execute('BEGIN IMMEDIATE')
        row=db.execute('SELECT last FROM limits WHERE key=?',(key,)).fetchone()
        now=time.time()
        if row and now-row['last']<seconds: return True
        db.execute('INSERT INTO limits VALUES (?,?) ON CONFLICT(key) DO UPDATE SET last=excluded.last',(key,now))
        db.execute('DELETE FROM limits WHERE last<?',(now-86400,))
        return False
@app.after_request
def headers(response):
    response.headers['X-Content-Type-Options']='nosniff'
    response.headers['X-Frame-Options']='DENY'
    response.headers['Referrer-Policy']='no-referrer'
    if request.path.startswith('/admin'): response.headers['Cache-Control']='no-store'
    return response
@app.get('/')
def home(): return send_file(Path(__file__).with_name('index.html'))
@app.post('/api/messages')
def receive():
    if not request.is_json: return jsonify(error='Formato inválido'),415
    data=request.get_json(silent=True)
    if not isinstance(data,dict): return jsonify(error='Formato inválido'),400
    name=data.get('name',''); message=data.get('message','')
    if not isinstance(name,str) or not isinstance(message,str): return jsonify(error='Formato inválido'),400
    name=name.strip(); message=message.strip()
    if len(name)>80 or not 1<=len(message)<=2000: return jsonify(error='Mensaje inválido'),400
    if limited('msg:'+str(request.remote_addr),5): return jsonify(error='Espera unos segundos'),429
    with connect() as db: db.execute('INSERT INTO messages(name,message) VALUES (?,?)',(name,message))
    return jsonify(ok=True),201
STYLE='<meta name="viewport" content="width=device-width,initial-scale=1"><style>body{background:#111020;color:#f5e8d2;font:16px system-ui;max-width:720px;margin:40px auto;padding:20px}input,button{padding:12px;margin:8px 0}article{border:1px solid #685b70;padding:20px;margin:12px 0;border-radius:12px}p{white-space:pre-wrap;overflow-wrap:anywhere}button{background:#efc77e;border:0;border-radius:6px}</style>'
@app.route('/admin',methods=['GET','POST'])
def admin():
    if request.method=='POST':
        if limited('login:'+str(request.remote_addr),3): abort(429)
        if not check_password_hash(PASSWORD_HASH,request.form.get('password','')): return 'Contraseña incorrecta',403
        session.clear();session['admin']=True;session['csrf']=secrets.token_hex(32)
        return redirect('/admin')
    if not session.get('admin'):
        return render_template_string(STYLE+'<h1>Acceso privado</h1><form method="post"><input type="password" name="password" required autocomplete="current-password"><button>Entrar</button></form>')
    with connect() as db: rows=db.execute('SELECT * FROM messages ORDER BY id DESC').fetchall()
    return render_template_string(STYLE+'<h1>Mensajes recibidos</h1><form method="post" action="/admin/logout"><input type="hidden" name="csrf" value="{{token}}"><button>Salir</button></form>{% for row in rows %}<article><strong>{{row.name or "Anónimo"}}</strong><small> · {{row.created_at}} UTC</small><p>{{row.message}}</p><form method="post" action="/admin/delete/{{row.id}}"><input type="hidden" name="csrf" value="{{token}}"><button>Eliminar</button></form></article>{% else %}<p>Todavía no hay mensajes.</p>{% endfor %}',rows=rows,token=session['csrf'])
def authorized():
    if not session.get('admin') or not secrets.compare_digest(session.get('csrf','!'),request.form.get('csrf','')): abort(403)
@app.post('/admin/delete/<int:mid>')
def delete(mid):
    authorized()
    with connect() as db: db.execute('DELETE FROM messages WHERE id=?',(mid,))
    return redirect('/admin')
@app.post('/admin/logout')
def logout():
    authorized();session.clear();return redirect('/admin')
