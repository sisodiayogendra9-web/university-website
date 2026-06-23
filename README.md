# University Website Backend (Python + SQLite)

MongoDB **nahi** use kiya gaya — sab kuch SQLite me save hota hai (ek single file `database.db`, koi alag se database install nahi karna).

## Kya kya milega is backend me
- Contact form ka data save hoga (`contact.html`)
- Blog comments save honge (`blog.html`)
- Same Flask app tumhari website (HTML/CSS/JS) bhi serve karega — isliye CORS ka koi tension nahi, sab `localhost:5000` pe chalega.

## Setup (sirf 3 steps)

### 1. Python install hona chahiye
Check karo:
```bash
python --version
```
Agar nahi hai to https://www.python.org/downloads/ se install kar lo.

### 2. Dependencies install karo
Is folder ke andar terminal khol kar:
```bash
pip install -r requirements.txt
```

### 3. Server chalao
```bash
python app.py
```

Terminal me ye dikhega:
```
Database ready -> .../database.db
Admin token (contact messages dekhne ke liye): admin123
* Running on http://127.0.0.1:5000
```

Ab browser me kholo: **http://127.0.0.1:5000**
Wahi tumhari poori website chalegi (Home, About, Courses, Blog, Contact — sab same).

## Forms kaise kaam karte hain
- `contact.html` ka form ab `formsubmit.co` use nahi karta — JS se directly `/api/contact` ko data bhejta hai, jo SQLite me save ho jaata hai.
- `blog.html` ka comment form bhi `/api/comments` pe data bhejta hai.

## Apna data dekhna ho to (Admin)

**Contact messages dekhna:**
```
http://127.0.0.1:5000/api/contact?token=admin123
```
(Token change karna ho to terminal me set karo: `set ADMIN_TOKEN=yourtoken` (Windows) ya `export ADMIN_TOKEN=yourtoken` (Mac/Linux) — server start karne se pehle.)

**Blog comments dekhna:**
```
http://127.0.0.1:5000/api/comments
```

## Apna images folder add karna na bhulein
HTML files me `images/...` path use ho rahi hai (logo, university photos etc). Apna `images` folder isi backend folder ke andar copy kar do, taaki website pehle jaisi dikhe.

## Database ko dekhna/manage karna (optional)
`database.db` ek normal SQLite file hai. Isko free tool **DB Browser for SQLite** (https://sqlitebrowser.org/) se kholke table format me data dekh sakte ho.

## Production pe deploy karna ho (live website)
Local testing ke liye `python app.py` kaafi hai. Real users ke liye deploy karna ho to:
- Render.com, Railway.app, ya PythonAnywhere — ye free/cheap options hai jahan Flask app easily deploy ho jaata hai.
- Production me `app.run(debug=True)` ko `debug=False` kar dena, aur `ADMIN_TOKEN` ko strong random value se replace karna.

Koi bhi issue aaye to bata dena, fix kar denge!
