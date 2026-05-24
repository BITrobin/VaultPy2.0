"""
Login View Module
Provides the user interface for Login in or regisering a new user account.
Handles user input for authentication and registration processes.
"""

from nicegui import ui, app
from controllers.auth import AuthController

#Main branding colors using Tailwind classes
BG_COLOR = 'bg-[#0a3d41]'
HEADER_COLOR = 'bg-[#f4ebd0]'
ACCENT_TEXT = 'text-[#0a3d41]'

def render_login_page():
    """
    Renders the authentication interface.
    Provides fields for user credentials and triggers login/registration flows.
    """
    ui.query('body').classes(f'font-mono {BG_COLOR}')

    with ui.column().classes('absolute-center items-center gap-0 w-96'):
        #Header containing the app title and beige background
        with ui.row().classes(f'w-full justify-center items-center {HEADER_COLOR} px-6 py-4 rounded-t-lg shadow-xl'):
            ui.icon('lock').classes(f'text-3xl {ACCENT_TEXT} mr-3')
            ui.label('VaultPy 2.0').classes(f'text-2xl font-bold {ACCENT_TEXT}')

        #Login form card with input fields and action buttons
        with ui.card().classes('w-full p-6 bg-white/10 border border-white/20 text-white rounded-b-lg rounded-t-none shadow-xl'):
            ui.label('Sign in to your vault').classes('text-white/50 text-sm mb-6')

            #Input fields for username and password
            username_input = ui.input('Username').classes('w-full mb-2').props('dark')
            password_input = ui.input('Password', password=True, password_toggle_button=True) \
            .classes('w-full mb-6').props('dark')

            def attempt_login():
                """
                Validates credentials against the database and logs the user in if successful.
                On successful login, stores the user_id in session storage and navigates to the vault page.
                On failure, displays a notification to the user
                """
                user_id, username = AuthController.login(username_input.value, password_input.value)
                if user_id:
                    app.storage.user['user_id'] = user_id
                    ui.navigate.to('/vault')
                else:
                    ui.notify('Wrong username or password.', color='negative')

            def attempt_register():
                """
                Attempts to create a new user account with the provided credentials
                On success, displays a positive notification. On failure (when username already exists), show a warning
                """
                success, msg = AuthController.register(username_input.value, password_input.value)
                ui.notify(msg, color='positive' if success else 'warning')
                if success:
                    attempt_login()


            #Action buttons for login and registration, triggering the assigned functions on click
            with ui.row().classes('w-full justify-between mt-2 gap-4'):
                ui.button('LOGIN', on_click=attempt_login) \
                    .classes('flex-1 rounded-md') \
                    .props('unelevated icon=login')

                ui.button('REGISTER', on_click=attempt_register) \
                    .classes('flex-1 text-amber-400 rounded-md') \
                    .props('flat icon=person_add color=none')