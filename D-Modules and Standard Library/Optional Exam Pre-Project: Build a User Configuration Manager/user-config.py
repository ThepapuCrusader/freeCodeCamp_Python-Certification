test_settings = {
    'theme': 'dark',
    'notifications': 'enabled',
    'volume': 'high'
}

def add_setting(dictionary, tuple_settings):
    if not isinstance(dictionary, dict):
        return 'The fuction should recieve a dictionary'

    clave = tuple_settings[0].lower()
    valor = tuple_settings[1].lower()

    for key in dictionary.keys():
        if key == clave:
            return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    
    dictionary[clave] = valor
    return f"Setting '{clave}' added with value '{valor}' successfully!"


def update_setting(dictionary, new_settings):
    if not isinstance(dictionary, dict):
        return 'The fuction should recieve a dictionary'

    clave = new_settings[0].lower()
    nuevo_valor = new_settings[1].lower()

    
    if clave in dictionary:
        dictionary.update({clave: nuevo_valor})
        return f"Setting '{clave}' updated to '{nuevo_valor}' successfully!"
    else:
        return f"Setting '{clave}' does not exist! Cannot update a non-existing setting."

def delete_setting(dictionary, to_remove):
    if not isinstance(dictionary, dict):
        return 'The fuction should recieve a dictionary'
    
    clave = to_remove.lower()

    if clave in dictionary:
        dictionary.pop(clave)
        return f"Setting '{clave}' deleted successfully!"
    elif clave not in dictionary:
        return 'Setting not found!'

def view_settings(dictionary):
    if not dictionary:
        return 'No settings available.'

    formatted_settings = 'Current User Settings:'

    for clave, valor in dictionary.items():
        formatted_settings += f'\n{clave.capitalize()}: {valor}'

    return formatted_settings + '\n'


print(add_setting({'theme': 'light', 'language': 'English'}, ('THEME', 'dark')))
print(add_setting({'theme': 'light'}, ('volume', 'high')))

print(update_setting({'theme': 'light'}, ('volume', 'high')))

print(delete_setting({'theme': 'light', 'language': 'English'}, ('theme')))
print(delete_setting({'theme': 'light', 'language': 'English'}, ('color')))

print(view_settings(test_settings))