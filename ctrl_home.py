"""
Esse arquivo é um exemplo de controller
"""

from flask import Blueprint, request, redirect, url_for, render_template, flash, session
from werkzeug.security import check_password_hash, generate_password_hash

from database import db
from models import User

bp = Blueprint(__name__, "HomeController")

@bp.route("/") # cria uma rota
def index(): # função que gerencia rota
    """ Página inicial"""
    if '_user_id' not in session:
        return redirect(url_for("auth.login"))
   
    return render_template("dashboard/index.html") # Renderiza um template

@bp.route("/dashboard") # cria uma rota
def dashboard(): # função que gerencia rota
    """ Painel de Vendas"""
    # remova o login
    import locale
    #Define a localização para português brasileiro
    locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
    vendas: list = [
        {"mes": "janeiro", "total": 139519.19 },
        {"mes": "fevereiro", "total": 131594.30 },
        {"mes": "março", "total": 140267.99 },
        {"mes": "abril", "total": 141530.20 },
        {"mes": "maio", "total": 137134.45 },
        {"mes": "junho", "total": 142300.80 },
        {"mes": "julho", "total": 125789.19 },
        {"mes": "agosto", "total": 188245.90 },
        {"mes": "setembro", "total": 176356.87 },
        {"mes": "outubro", "total": 180240.50 },
        {"mes": "novembro", "total": 190889.79 },
        {"mes": "dezembro", "total": 187388.90 },
    ] # fim lista vendas
   
    return render_template("dashboard/index.html", title="Painel de Vendas", vendas=vendas, locale=locale) # Renderiza um template
