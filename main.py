"""
Application Entry Point
Initializes the database, defines routing for the NiceGUI web application,
and starts the server instance.
"""
from nicegui import ui, app
from models.database import init_db
from views.login_view import render_login_page
from views.vault_view import render_vault_page

#initialize the database and create tables if they dont exist
init_db()

@ui.page('/login')
def login_page():
    """
    Route: /login
    Renders the authentication page for user sign-in and registration.
    """
    render_login_page()

@ui.page('/vault')
def vault_page():
    """
    Route: /vault
    Renders the main vault dashboard.
    """
    render_vault_page()

@ui.page('/')
def main_page():
    """
    Route: /
    Redirects users to the appropriate page based on their authentication status.
    """
    ui.navigate.to('/vault' if app.storage.user.get('user_id') else '/login')

if __name__ in {"__main__", "__mp_main__"}:
    # Start the NiceGUI application with a storage secret for cookie management.
    ui.run(storage_secret='ein_super_geheimes_langes_passwort_fuer_die_cookies')