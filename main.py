from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from starlette.middleware.sessions import SessionMiddleware

app = FastAPI()

app.add_middleware(SessionMiddleware, secret_key="supersecretkey")

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# ---------- LOGIN PAGE ----------

@app.get("/")
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
def login(request: Request, username: str = Form(...), password: str = Form(...)):
    
    # Hardcoded credentials
    if username == "admin" and password == "admin123":
        request.session["user"] = username
        return RedirectResponse("/dashboard", status_code=302)
    
    return templates.TemplateResponse("login.html", {
        "request": request,
        "error": "Invalid credentials"
    })

# ---------- DASHBOARD (Protected) ----------

@app.get("/dashboard")
def dashboard(request: Request):
    if "user" not in request.session:
        return RedirectResponse("/", status_code=302)

    return templates.TemplateResponse("dashboard.html", {"request": request})

# ---------- CALLS (Protected) ----------

@app.get("/calls")
def calls(request: Request):
    if "user" not in request.session:
        return RedirectResponse("/", status_code=302)

    return templates.TemplateResponse("calls.html", {"request": request})

# ---------- LOGOUT ----------

@app.get("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/", status_code=302)