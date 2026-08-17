# app.py - FULLY WORKING API PANEL v3.1
from flask import Flask, request, jsonify, render_template_string, redirect, session
import requests
import json
import os
import re
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'bhenchod_teri_ma_ki_chut_6969_$%^&*()'

# ============================================
# 🔥 CONFIG
# ============================================
ADMIN_PASSWORD = "satvir_exploits_2026"
DB_FILE = "db.json"

# Real APIs - TERI WALI
TRUECALLER_API = "https://x-trace-jitendr-truecaller-gift-api-omega.vercel.app/api.php?service=info-api&key=@x_TRACEOWNER&number={}"
TG_API = "https://new-tg-api-clone.vercel.app/api?key=@x_TRACEOWNER&type=uers&term={}"
HIGH_TECH_API = "https://x-trace-high-tech-api-num-full-info.vercel.app/api?key=@x_TRACEOWNER&number={}"

# ============================================
# 📦 DATABASE
# ============================================
def init_db():
    if not os.path.exists(DB_FILE):
        default = {
            "settings": {
                "developer": "@SATVIR_EXPLOITS",
                "owner": "@SATVIR_EXPLOITS",
                "channel": "@freehackingg",
                "expiry": "2026-12-31",
                "limit": "100",
                "selected_key": "satvirvechiletonum",
                "api_type": "truecaller"
            },
            "api_keys": {
                "satvirvechiletonum": {"type": "all", "active": True},
                "demo2day": {"type": "all", "active": True},
                "demo3day": {"type": "all", "active": True}
            }
        }
        with open(DB_FILE, 'w') as f:
            json.dump(default, f, indent=2)

def read_db():
    with open(DB_FILE, 'r') as f:
        return json.load(f)

def write_db(data):
    with open(DB_FILE, 'w') as f:
        json.dump(data, f, indent=2)

init_db()

# ============================================
# 🚀 HTML - SIMPLE & CLEAN
# ============================================
HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🔥 EXPLOITS API v3</title>
    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Rajdhani', sans-serif;
            background: #0a0a0f;
            min-height: 100vh;
            color: #fff;
        }
        .navbar {
            background: rgba(10,10,20,0.95);
            padding: 12px 25px;
            border-bottom: 1px solid rgba(255,153,51,0.1);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .navbar-brand {
            font-family: 'Orbitron', monospace;
            font-size: 20px;
            font-weight: 900;
            color: #FF9933;
        }
        .navbar-brand span { color: #00ff66; }
        .container {
            max-width: 800px;
            margin: 25px auto;
            padding: 0 15px;
        }
        .card {
            background: rgba(10,10,20,0.9);
            border-radius: 20px;
            padding: 25px;
            border: 1px solid rgba(255,153,51,0.06);
            margin-bottom: 18px;
        }
        .card-title {
            font-family: 'Orbitron', monospace;
            font-size: 16px;
            color: #FF9933;
            margin-bottom: 18px;
        }
        .card-title i { margin-right: 10px; }
        .row { display: flex; gap: 12px; flex-wrap: wrap; }
        .col { flex: 1; min-width: 180px; }
        .form-group {
            margin-bottom: 12px;
        }
        .form-group label {
            display: block;
            font-size: 9px;
            color: rgba(255,255,255,0.2);
            text-transform: uppercase;
            letter-spacing: 2px;
            margin-bottom: 4px;
        }
        .form-group label i { color: #FF9933; margin-right: 5px; }
        .form-control {
            width: 100%;
            padding: 10px 14px;
            background: rgba(255,255,255,0.03);
            border: 1px solid rgba(255,255,255,0.06);
            border-radius: 10px;
            color: #fff;
            font-size: 13px;
            font-family: 'Rajdhani', sans-serif;
            outline: none;
            transition: 0.3s;
        }
        .form-control:focus {
            border-color: #FF9933;
            background: rgba(255,153,51,0.05);
        }
        .form-control option { background: #1a1a2a; }
        .btn {
            padding: 12px 25px;
            border: none;
            border-radius: 12px;
            font-weight: 700;
            font-size: 14px;
            cursor: pointer;
            transition: 0.3s;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-family: 'Rajdhani', sans-serif;
        }
        .btn-primary {
            background: linear-gradient(135deg, #FF9933, #e68a00);
            color: #0a0a0f;
        }
        .btn-primary:hover { transform: translateY(-2px); box-shadow: 0 10px 40px rgba(255,153,51,0.2); }
        .btn-success {
            background: linear-gradient(135deg, #00ff66, #00cc52);
            color: #0a0a0f;
        }
        .btn-success:hover { transform: translateY(-2px); box-shadow: 0 10px 40px rgba(0,255,102,0.2); }
        .btn-danger {
            background: linear-gradient(135deg, #ff4444, #cc0000);
            color: #fff;
        }
        .btn-sm { padding: 6px 14px; font-size: 10px; }
        .btn-block { width: 100%; }
        .btn:disabled { opacity: 0.4; cursor: not-allowed; transform: none !important; }
        
        .result-box {
            display: none;
            margin-top: 18px;
            padding: 18px;
            background: rgba(0,255,102,0.03);
            border: 1px solid rgba(0,255,102,0.08);
            border-radius: 14px;
            animation: fadeIn 0.5s ease;
        }
        .result-box.show { display: block; }
        .result-box .url {
            font-family: 'Courier New', monospace;
            font-size: 11px;
            color: #00ff66;
            background: rgba(0,0,0,0.3);
            padding: 10px;
            border-radius: 8px;
            word-break: break-all;
            margin: 8px 0;
        }
        .result-box .info-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 6px;
            font-size: 10px;
            color: rgba(255,255,255,0.2);
            margin-top: 8px;
        }
        .result-box .info-grid span { color: #FF9933; }
        
        .loader {
            display: none;
            text-align: center;
            padding: 15px;
        }
        .loader.show { display: block; }
        .loader .spinner {
            width: 25px;
            height: 25px;
            border: 3px solid rgba(255,153,51,0.1);
            border-top: 3px solid #FF9933;
            border-radius: 50%;
            animation: spin 0.8s linear infinite;
            margin: 0 auto 8px;
        }
        @keyframes spin { 0% { transform: rotate(0); } 100% { transform: rotate(360deg); } }
        
        .error-msg {
            color: #ff4444;
            font-size: 12px;
            text-align: center;
            margin-top: 8px;
            display: none;
        }
        .error-msg.show { display: block; }
        
        .login-box { max-width: 380px; margin: 40px auto; }
        .login-box h2 { text-align: center; color: #FF9933; font-family: 'Orbitron', monospace; font-size: 18px; margin-bottom: 20px; }
        
        .api-tabs {
            display: flex;
            gap: 8px;
            margin-bottom: 15px;
            flex-wrap: wrap;
        }
        .api-tab {
            padding: 8px 18px;
            background: rgba(255,255,255,0.03);
            border: 1px solid rgba(255,255,255,0.06);
            border-radius: 10px;
            cursor: pointer;
            font-size: 12px;
            font-weight: 600;
            transition: 0.3s;
            color: rgba(255,255,255,0.2);
            font-family: 'Rajdhani', sans-serif;
        }
        .api-tab:hover { border-color: rgba(255,153,51,0.2); }
        .api-tab.active {
            background: rgba(255,153,51,0.08);
            border-color: #FF9933;
            color: #FF9933;
        }
        .api-tab i { margin-right: 6px; }
        
        .key-list {
            display: flex;
            flex-wrap: wrap;
            gap: 6px;
            margin: 8px 0;
        }
        .key-tag {
            background: rgba(255,153,51,0.05);
            border: 1px solid rgba(255,153,51,0.08);
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 10px;
            font-family: 'Courier New', monospace;
            color: rgba(255,255,255,0.3);
        }
        .key-tag.active { border-color: #00ff66; color: #00ff66; }
        .key-tag .badge {
            background: rgba(0,255,102,0.1);
            color: #00ff66;
            font-size: 7px;
            padding: 2px 6px;
            border-radius: 10px;
            margin-left: 4px;
        }
        
        @keyframes fadeIn {
            0% { opacity: 0; transform: translateY(10px); }
            100% { opacity: 1; transform: translateY(0); }
        }
        
        @media (max-width: 600px) {
            .navbar { padding: 10px 15px; flex-direction: column; gap: 5px; }
            .navbar-brand { font-size: 16px; }
            .card { padding: 15px; }
            .result-box .info-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>

<div class="navbar">
    <div class="navbar-brand">
        <i class="fas fa-skull"></i> EXPLOITS<span>API</span>
    </div>
    <div style="color:rgba(255,255,255,0.3);font-size:11px;">
        {% if logged_in %}
            <i class="fas fa-user-shield"></i> Admin • <a href="/admin/logout" style="color:rgba(255,255,255,0.2);text-decoration:none;">LOGOUT</a>
        {% else %}
            <i class="fas fa-lock"></i> Guest
        {% endif %}
    </div>
</div>

<div class="container">

{% if not logged_in %}
    <div class="card login-box">
        <h2><i class="fas fa-skull"></i> ADMIN ACCESS</h2>
        {% if login_error %}
            <div style="color:#ff4444;text-align:center;margin-bottom:15px;font-size:13px;">{{ login_error }}</div>
        {% endif %}
        <form method="POST" action="/admin/login">
            <input type="password" name="password" class="form-control" placeholder="Enter Admin Password" required>
            <button class="btn btn-primary btn-block" type="submit">UNLOCK <i class="fas fa-unlock"></i></button>
        </form>
    </div>
{% else %}
    
    <!-- 🔑 API Keys -->
    <div class="card">
        <div class="card-title"><i class="fas fa-key"></i> API Keys</div>
        <div class="key-list">
            {% for key in all_keys %}
                <span class="key-tag {% if key == selected_key %}active{% endif %}">
                    {{ key }}
                    {% if key == selected_key %}<span class="badge">ACTIVE</span>{% endif %}
                </span>
            {% endfor %}
        </div>
        <div style="margin-top:10px;display:flex;gap:8px;flex-wrap:wrap;">
            <div style="flex:1;min-width:120px;">
                <input type="text" id="newKeyInput" class="form-control" placeholder="Add new key..." style="font-size:11px;">
            </div>
            <button class="btn btn-success btn-sm" onclick="addKey()"><i class="fas fa-plus"></i> Add</button>
            <button class="btn btn-danger btn-sm" onclick="deleteKey()"><i class="fas fa-trash"></i> Delete</button>
        </div>
    </div>
    
    <!-- 📝 Create API -->
    <div class="card">
        <div class="card-title"><i class="fas fa-rocket"></i> Create API</div>
        
        <div class="api-tabs">
            <div class="api-tab active" data-api="truecaller" onclick="switchAPI('truecaller')">
                <i class="fas fa-phone"></i> Truecaller
            </div>
            <div class="api-tab" data-api="tg" onclick="switchAPI('tg')">
                <i class="fab fa-telegram"></i> TG Info
            </div>
            <div class="api-tab" data-api="hightech" onclick="switchAPI('hightech')">
                <i class="fas fa-microchip"></i> High-Tech
            </div>
        </div>
        
        <div class="row">
            <div class="col">
                <div class="form-group">
                    <label><i class="fas fa-key"></i> API Key</label>
                    <select id="apiKeySelect" class="form-control">
                        {% for key in all_keys %}
                            <option value="{{ key }}" {% if key == selected_key %}selected{% endif %}>{{ key }}</option>
                        {% endfor %}
                    </select>
                </div>
            </div>
            <div class="col">
                <div class="form-group">
                    <label><i class="fas fa-robot"></i> API Type</label>
                    <select id="apiType" class="form-control">
                        <option value="truecaller">📞 Truecaller</option>
                        <option value="tg">💬 TG Info</option>
                        <option value="hightech">🔬 High-Tech</option>
                    </select>
                </div>
            </div>
        </div>
        
        <div class="row">
            <div class="col">
                <div class="form-group">
                    <label><i class="fas fa-user-tie"></i> Owner</label>
                    <input type="text" id="ownerName" class="form-control" value="{{ own }}">
                </div>
            </div>
            <div class="col">
                <div class="form-group">
                    <label><i class="fas fa-user-cog"></i> Developer</label>
                    <input type="text" id="devName" class="form-control" value="{{ dev }}">
                </div>
            </div>
        </div>
        
        <div class="row">
            <div class="col">
                <div class="form-group">
                    <label><i class="fas fa-hashtag"></i> Channel</label>
                    <input type="text" id="channelName" class="form-control" value="{{ ch }}">
                </div>
            </div>
            <div class="col">
                <div class="form-group">
                    <label><i class="fas fa-calendar"></i> Expiry</label>
                    <input type="date" id="expiryDate" class="form-control" value="{{ expiry }}">
                </div>
            </div>
        </div>
        
        <div class="form-group">
            <label><i class="fas fa-infinity"></i> Daily Limit (0 = Unlimited)</label>
            <input type="number" id="dailyLimit" class="form-control" value="{{ limit }}">
        </div>
        
        <button class="btn btn-success btn-block" onclick="createAPI()" id="createBtn">
            <i class="fas fa-bolt"></i> CREATE API
        </button>
        
        <div class="loader" id="loader">
            <div class="spinner"></div>
            <p style="color:rgba(255,255,255,0.1);font-size:11px;letter-spacing:2px;">GENERATING...</p>
        </div>
        
        <div class="result-box" id="resultBox">
            <div style="text-align:center;margin-bottom:8px;">
                <i class="fas fa-check-circle" style="color:#00ff66;font-size:30px;"></i>
                <div style="font-family:'Orbitron',monospace;font-size:14px;color:#00ff66;margin-top:4px;">API CREATED</div>
            </div>
            <div class="url" id="apiUrl">https://example.com</div>
            <button class="btn btn-sm btn-primary" onclick="copyUrl()"><i class="fas fa-copy"></i> Copy URL</button>
            <div class="info-grid">
                <div>🔑 Key: <span id="showApiKey">-</span></div>
                <div>📅 Expiry: <span id="showExpiry">-</span></div>
                <div>🏷️ Owner: <span id="showOwner">-</span></div>
                <div>👑 Dev: <span id="showDev">-</span></div>
                <div>📢 Channel: <span id="showChannel">-</span></div>
                <div>📊 Limit: <span id="showLimit">-</span></div>
            </div>
        </div>
        
        <div class="error-msg" id="errorMsg"></div>
    </div>
    
{% endif %}

</div>

<script>
let currentAPI = 'truecaller';

function switchAPI(api) {
    currentAPI = api;
    document.querySelectorAll('.api-tab').forEach(tab => {
        tab.classList.remove('active');
        if(tab.dataset.api === api) tab.classList.add('active');
    });
    document.getElementById('apiType').value = api;
}

async function createAPI() {
    const apiKey = document.getElementById('apiKeySelect').value;
    const owner = document.getElementById('ownerName').value.trim();
    const dev = document.getElementById('devName').value.trim();
    const channel = document.getElementById('channelName').value.trim();
    const expiry = document.getElementById('expiryDate').value;
    const limit = document.getElementById('dailyLimit').value;
    const apiType = document.getElementById('apiType').value;
    
    if (!apiKey || !owner || !dev || !channel || !expiry) {
        showError('Fill all fields!');
        return;
    }
    
    const btn = document.getElementById('createBtn');
    btn.disabled = true;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Creating...';
    document.getElementById('loader').classList.add('show');
    document.getElementById('resultBox').classList.remove('show');
    hideError();
    
    try {
        const formData = new URLSearchParams();
        formData.append('api_key', apiKey);
        formData.append('owner', owner);
        formData.append('developer', dev);
        formData.append('channel', channel);
        formData.append('expiry', expiry);
        formData.append('limit', limit);
        formData.append('api_type', apiType);
        
        await fetch('/admin/settings', {
            method: 'POST',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
            body: formData.toString()
        });
        
        const apiUrl = window.location.origin + '/api/v1/info?key=' + apiKey + '&query=ENTER_' + apiType.toUpperCase();
        
        document.getElementById('apiUrl').textContent = apiUrl;
        document.getElementById('showApiKey').textContent = apiKey;
        document.getElementById('showExpiry').textContent = expiry;
        document.getElementById('showOwner').textContent = owner;
        document.getElementById('showDev').textContent = dev;
        document.getElementById('showChannel').textContent = channel;
        document.getElementById('showLimit').textContent = limit === '0' ? '♾️ Unlimited' : limit;
        document.getElementById('resultBox').classList.add('show');
        
    } catch(e) {
        showError('Error: ' + e.message);
    } finally {
        document.getElementById('loader').classList.remove('show');
        btn.disabled = false;
        btn.innerHTML = '<i class="fas fa-bolt"></i> CREATE API';
    }
}

function copyUrl() {
    const text = document.getElementById('apiUrl').textContent;
    navigator.clipboard.writeText(text).then(() => alert('✅ Copied!')).catch(() => {
        const range = document.createRange();
        range.selectNode(document.getElementById('apiUrl'));
        window.getSelection().removeAllRanges();
        window.getSelection().addRange(range);
        document.execCommand('copy');
        alert('✅ Copied!');
    });
}

async function addKey() {
    const input = document.getElementById('newKeyInput');
    const key = input.value.trim();
    if (!key) { alert('Enter a key first!'); return; }
    try {
        const resp = await fetch('/admin/add_key', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ key: key })
        });
        const data = await resp.json();
        if (data.success) {
            location.reload();
        } else {
            alert('Failed: ' + data.error);
        }
    } catch(e) {
        alert('Error: ' + e.message);
    }
}

async function deleteKey() {
    const select = document.getElementById('apiKeySelect');
    const key = select.value;
    if (!key) { alert('Select a key first!'); return; }
    if (!confirm('Delete key: ' + key + '?')) return;
    try {
        const resp = await fetch('/admin/delete_key', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ key: key })
        });
        const data = await resp.json();
        if (data.success) {
            location.reload();
        } else {
            alert('Failed: ' + data.error);
        }
    } catch(e) {
        alert('Error: ' + e.message);
    }
}

function showError(msg) {
    const el = document.getElementById('errorMsg');
    el.textContent = '⚠️ ' + msg;
    el.classList.add('show');
}

function hideError() {
    document.getElementById('errorMsg').classList.remove('show');
}
</script>

</body>
</html>
"""

# ============================================
# 🚀 ROUTES
# ============================================

@app.route('/')
def home():
    db = read_db()
    settings = db['settings']
    all_keys = list(db['api_keys'].keys())
    return render_template_string(HTML,
        logged_in=session.get('admin', False),
        dev=settings.get('developer', '@SATVIR_EXPLOITS'),
        own=settings.get('owner', '@SATVIR_EXPLOITS'),
        ch=settings.get('channel', '@freehackingg'),
        all_keys=all_keys,
        selected_key=settings.get('selected_key', all_keys[0] if all_keys else ''),
        expiry=settings.get('expiry', '2026-12-31'),
        limit=settings.get('limit', '100'),
        login_error=None
    )

@app.route('/admin/login', methods=['POST'])
def admin_login():
    password = request.form.get('password')
    if password == ADMIN_PASSWORD:
        session['admin'] = True
        return redirect('/')
    else:
        db = read_db()
        settings = db['settings']
        all_keys = list(db['api_keys'].keys())
        return render_template_string(HTML,
            logged_in=False,
            dev=settings.get('developer', '@SATVIR_EXPLOITS'),
            own=settings.get('owner', '@SATVIR_EXPLOITS'),
            ch=settings.get('channel', '@freehackingg'),
            all_keys=all_keys,
            selected_key=settings.get('selected_key', all_keys[0] if all_keys else ''),
            expiry=settings.get('expiry', '2026-12-31'),
            limit=settings.get('limit', '100'),
            login_error="❌ Wrong password!"
        )

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    return redirect('/')

@app.route('/admin/settings', methods=['POST'])
def admin_settings():
    db = read_db()
    db['settings'].update({
        "developer": request.form.get('developer', '@SATVIR_EXPLOITS'),
        "owner": request.form.get('owner', '@SATVIR_EXPLOITS'),
        "channel": request.form.get('channel', '@freehackingg'),
        "expiry": request.form.get('expiry', '2026-12-31'),
        "limit": request.form.get('limit', '100'),
        "api_type": request.form.get('api_type', 'truecaller'),
        "selected_key": request.form.get('api_key', '')
    })
    write_db(db)
    return "OK"

@app.route('/admin/add_key', methods=['POST'])
def add_key():
    if not session.get('admin'):
        return jsonify({"success": False, "error": "Unauthorized"}), 401
    data = request.json
    key = data.get('key', '').strip()
    if not key:
        return jsonify({"success": False, "error": "Empty key"}), 400
    db = read_db()
    if key in db['api_keys']:
        return jsonify({"success": False, "error": "Key already exists"}), 400
    db['api_keys'][key] = {"type": "all", "active": True}
    write_db(db)
    return jsonify({"success": True})

@app.route('/admin/delete_key', methods=['POST'])
def delete_key():
    if not session.get('admin'):
        return jsonify({"success": False, "error": "Unauthorized"}), 401
    data = request.json
    key = data.get('key', '').strip()
    if not key:
        return jsonify({"success": False, "error": "Empty key"}), 400
    if key == 'satvirvechiletonum':
        return jsonify({"success": False, "error": "Cannot delete master key"}), 400
    db = read_db()
    if key in db['api_keys']:
        del db['api_keys'][key]
        write_db(db)
        return jsonify({"success": True})
    return jsonify({"success": False, "error": "Key not found"}), 404

# ============================================
# 🌐 MAIN API - FULLY WORKING
# ============================================
@app.route('/api/v1/info', methods=['GET'])
def fetch_info():
    key = request.args.get('key')
    query = request.args.get('query')
    
    db = read_db()
    settings = db['settings']
    dev = settings.get('developer', '@SATVIR_EXPLOITS')
    own = settings.get('owner', '@SATVIR_EXPLOITS')
    ch = settings.get('channel', '@freehackingg')
    expiry = settings.get('expiry', '2026-12-31')
    
    all_keys = db['api_keys']
    
    if not key or not query:
        return jsonify({"success": False, "error": "Missing key or query", "developer": dev, "owner": own, "channel": ch}), 400
    
    if key not in all_keys:
        return jsonify({"success": False, "error": "Invalid API Key!", "developer": dev, "owner": own, "channel": ch}), 401
    
    # Check expiry
    try:
        today = datetime.now().date()
        expiry_date = datetime.strptime(expiry, '%Y-%m-%d').date()
        if (expiry_date - today).days < 0:
            return jsonify({"success": False, "error": "API Key Expired!", "developer": dev, "owner": own, "channel": ch, "api_valid_until": expiry}), 403
    except:
        pass
    
    # Extract number from query
    # Query formats: ENTER_TRUECALLER_9973700987, ENTER_TG_8527963855, ENTER_HIGHTECH_9006640786
    number = None
    if query.startswith('ENTER_'):
        parts = query.split('_')
        if len(parts) >= 3:
            number = parts[2]
        elif len(parts) == 2:
            number = parts[1]
    
    # If still no number, try regex
    if not number or not number.isdigit():
        numbers = re.findall(r'\d{10,}', query)
        if numbers:
            number = numbers[0]
        else:
            return jsonify({"success": False, "error": "No valid number found in query. Use: ENTER_TRUECALLER_9973700987", "developer": dev, "owner": own, "channel": ch}), 400
    
    # Determine API type
    api_type = settings.get('api_type', 'truecaller')
    if 'TRUECALLER' in query.upper():
        api_type = 'truecaller'
    elif 'TG' in query.upper():
        api_type = 'tg'
    elif 'HIGHTECH' in query.upper():
        api_type = 'hightech'
    
    # Call the actual API
    try:
        result = None
        if api_type == 'truecaller':
            url = TRUECALLER_API.format(number)
            r = requests.get(url, timeout=15)
            if r.status_code == 200:
                result = r.json()
            else:
                return jsonify({"success": False, "error": f"Truecaller API returned {r.status_code}", "developer": dev, "owner": own, "channel": ch}), r.status_code
                
        elif api_type == 'tg':
            url = TG_API.format(number)
            r = requests.get(url, timeout=15)
            if r.status_code == 200:
                result = r.json()
            else:
                return jsonify({"success": False, "error": f"TG API returned {r.status_code}", "developer": dev, "owner": own, "channel": ch}), r.status_code
                
        elif api_type == 'hightech':
            url = HIGH_TECH_API.format(number)
            r = requests.get(url, timeout=15)
            if r.status_code == 200:
                result = r.json()
            else:
                return jsonify({"success": False, "error": f"High-Tech API returned {r.status_code}", "developer": dev, "owner": own, "channel": ch}), r.status_code
        else:
            return jsonify({"success": False, "error": "Unknown API type", "developer": dev, "owner": own, "channel": ch}), 400
        
        if result:
            if isinstance(result, dict):
                result['developer'] = dev
                result['owner'] = own
                result['channel'] = ch
                result['api_valid_until'] = expiry
                result['api_type'] = api_type
                result['queried_number'] = number
            return jsonify(result)
        else:
            return jsonify({"success": False, "error": "Empty response from API", "developer": dev, "owner": own, "channel": ch}), 503
            
    except requests.exceptions.Timeout:
        return jsonify({"success": False, "error": "Request timeout", "developer": dev, "owner": own, "channel": ch}), 504
    except requests.exceptions.ConnectionError:
        return jsonify({"success": False, "error": "Connection error", "developer": dev, "owner": own, "channel": ch}), 503
    except Exception as e:
        return jsonify({"success": False, "error": str(e), "developer": dev, "owner": own, "channel": ch}), 500

@app.route('/api/test')
def api_test():
    db = read_db()
    settings = db['settings']
    return jsonify({
        "status": "🔥 EXPLOITS API v3.1 ONLINE",
        "developer": settings.get('developer'),
        "owner": settings.get('owner'),
        "channel": settings.get('channel'),
        "available_keys": list(db['api_keys'].keys()),
        "expiry": settings.get('expiry'),
        "apis": ["Truecaller", "TG Info", "High-Tech"],
        "version": "3.1"
    })

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)