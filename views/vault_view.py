"""
Vault View Module
Provides the user interface for managing stored credentials, including
adding, viewing, editing, and deleting vault entries.
"""

from nicegui import ui, app
from controllers.vault_manager import VaultController
from controllers.security import SecurityController

#Some icons for credential categorization
ICON_LIST = [
    'vpn_key', 'public', 'email', 'videogame_asset', 'account_balance', 
    'shopping_cart', 'smartphone', 'laptop', 'cloud', 'lock', 
    'home', 'palette', 'library_music', 'photo_camera', 'local_pizza'
]
#Main branding colors using Tailwind classes
BG_COLOR = 'bg-[#0a3d41]'      
HEADER_COLOR = 'bg-[#f4ebd0]'  
ACCENT_TEXT = 'text-[#0a3d41]' 

def render_vault_page():
    """
    Renders the main vault dashboard.
    Performs an authentication check and initializes the layout components.
    """
    #redirect to login if not authenticated
    user_id = app.storage.user.get('user_id')
    if not user_id:
        ui.navigate.to('/login')
        return

    ui.query('body').classes(f'font-mono {BG_COLOR}')

    with ui.column().classes('w-full max-w-5xl mx-auto mt-8 p-4 font-mono'):
        
        #Header with title and logout button
        with ui.row().classes(f'w-full justify-between items-center {HEADER_COLOR} p-6 rounded-lg shadow-xl'):
            ui.label('VaultPy 2.0').classes(f'text-2xl font-bold {ACCENT_TEXT}')
            ui.button('LOGOUT', on_click=lambda: [app.storage.user.clear(), ui.navigate.to('/login')]) \
                .classes(f'px-6 py-2 rounded-md text-white bg-red-900 hover:bg-red-800 transition-colors') \
                .props('unelevated icon=logout color=none')
        #Input form for creating new credentials
        with ui.card().classes('w-full mt-6 p-6 bg-white/10 border border-white/20 text-white'):
            ui.label('Add New Credentials').classes('text-sm opacity-70 mb-4')
            with ui.row().classes('w-full items-center gap-4'):
                
                icon_in = ui.select(ICON_LIST, label='Icon').classes('w-32').props('dark standout')
                web_in = ui.input('Website').classes('flex-1').props('dark')
                user_in = ui.input('User').classes('flex-1').props('dark')
                pw_in = ui.input('Password').classes('flex-1').props('dark')

                #Genereate a random password and fill the password field using the genereate_password method from the SecurityController
                ui.button(icon='autorenew', on_click=lambda: pw_in.set_value(SecurityController.generate_password())) \
                    .classes('text-amber-400').props('flat color=none').tooltip('Generate Password')
                
                def quick_save():
                    """
                    Save new credentials to the vault. Uses the selected icon or defaults to 'lock' if none is chosen.
                    """
                    chosen_icon = icon_in.value if icon_in.value else 'lock'
                    success, msg = VaultController.add_entry(user_id, web_in.value, user_in.value, pw_in.value, chosen_icon)
                    if not success:
                        ui.notify(msg, color='negative')
                        return
                    ui.navigate.to('/vault')

                ui.button('SAVE', on_click=quick_save) \
                    .classes('px-6 text-white rounded-md') \
                    .props('unelevated icon=save')


        entries = VaultController.get_entries(user_id)
        #Display existing vault entries or a message if none are stored
        if not entries:
            ui.label('No stored credentials :(').classes('text-white/30 italic')
        else:
            ui.label('Stored Credentials').classes('text-white/50 text-sm mt-8 mb-2 ml-2')
            for entry in entries:
                with ui.card().classes('w-full mb-3 bg-white/5 border border-white/10 text-white'):
                    with ui.row().classes('w-full justify-between items-center p-2'):
                        #Display the entry details with the chosen icon, website, username, and masked password
                        with ui.row().classes('gap-8 items-center'):
                            ui.icon(entry['icon']).classes('text-2xl text-amber-400 w-8') 
                            ui.label(entry['website']).classes('font-bold text-amber-400 flex-grow min-w-[100px] truncate whitespace-nowrap')
                            ui.label(f"User: {entry['login_name']}").classes('opacity-80 flex-grow min-w-[150px] truncate whitespace-nowrap')
                            ui.label(f"PW: {'*' * 8}").classes('opacity-50 flex-shrink-0 whitespace-nowrap')

                        #Action buttons for copying password, editing, and deleting the credential
                        with ui.row().classes('gap-1 flex-shrink-0'):
                            ui.button(icon='content_copy', on_click=lambda p=entry['password']: [
                                ui.clipboard.write(p),
                                ui.notify('Copied')
                            ]).classes('text-white-400').props('flat size=sm color=none').tooltip('Copy Password')
                            ui.button(icon='edit', on_click=lambda e=entry: open_edit_dialog(e)) \
                                .classes('text-amber-400').props('flat size=sm color=none').tooltip('Edit Credentials')
                            ui.button(icon='delete_forever',on_click=lambda e=entry: confirm_delete(e['id'], e['website'])) \
                                .classes('text-red-900') \
                                .props('flat size=sm color=none') \
                                .tooltip('Delete Credentials')

def open_edit_dialog(e_data):
    """
    Opens a modal dialog to update/edit an existing vault entry.

    Args:
        e_data: The dictionary containing existing entry record data.
    """
    with ui.dialog() as dialog, ui.card().classes(f'p-6 {BG_COLOR} border border-white/20 text-white font-mono'):
        ui.label('Edit Credentials').classes('text-amber-400 mb-4')
        e_icon = ui.select(ICON_LIST, label='Icon', value=e_data['icon']).classes('w-full').props('dark')
        e_web = ui.input('Source', value=e_data['website']).classes('w-full').props('dark')
        e_user = ui.input('User', value=e_data['login_name']).classes('w-full').props('dark')
        e_pw = ui.input('Password', value=e_data['password']).classes('w-full mb-4').props('dark')
        
        def save_changes():
            '''
            Save changes to the vault entry with validation.
            '''
            success, msg = VaultController.update_entry(e_data['id'], e_web.value, e_user.value, e_pw.value, e_icon.value)
            if not success:
                ui.notify(msg, color='negative')
                return
            dialog.close()
            ui.navigate.to('/vault')
        
        ui.button('SAVE CHANGES', on_click=save_changes).classes('w-full text-white rounded-md') \
          .props('unelevated')
    dialog.open()

def confirm_delete(entry_id, entry_name):
    """
    Presents a confirmation dialog before proceeding with deletion.

    Args:
        entry_id: The unique identifier of the entry to be deleted.
        entry_name: Display name of the website to confirm with the user.
    """
    with ui.dialog() as dialog, ui.card().classes(f'p-6 {BG_COLOR} border border-white/20 text-white font-mono'):
        ui.label('Confirm Deletion').classes('text-red-500 text-lg font-bold mb-2')
        ui.label(f'Are you sure you want to delete the credentials for "{entry_name}"?').classes('mb-6')
        
        with ui.row().classes('w-full justify-end gap-4'):
            ui.button('CANCEL', on_click=dialog.close).classes('text-white').props('flat')
            ui.button('DELETE', on_click=lambda: [
                VaultController.delete_entry(entry_id),
                ui.notify(f'Deleted {entry_name}', color='negative'),
                dialog.close(),
                ui.navigate.to('/vault')
            ]).classes('bg-red-900 text-white px-4') 
    dialog.open()