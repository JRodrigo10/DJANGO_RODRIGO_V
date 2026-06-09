import os
import glob

template_dir = r'c:\Users\Rodrigo\OneDrive\Documents\GitHub\DJANGO_RODRIGO_IV\DJANGO_PRUEBA\mi_proyecto_django\template\backend'

translations = {
    'ADD NEW': 'NUEVO',
    'EXPORT': 'EXPORTAR',
    'placeholder="Search"': 'placeholder="Buscar"',
    'placeholder="Search Last name"': 'placeholder="Buscar apellido"',
    '>Results<': '>Resultados<',
    'Results 1 to': 'Resultados 1 a',
    '>Action<': '>Acciones<',
    '>Page<': '>Página<',
    'Admin dashboard': 'Panel de Administración',
    'DJANGO CRUD GENERATOR': 'GENERADOR CRUD DJANGO'
}

html_files = glob.glob(os.path.join(template_dir, '*.html'))

for file_path in html_files:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    modified = False
    for eng, spa in translations.items():
        if eng in content:
            content = content.replace(eng, spa)
            modified = True
            
    if modified:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)

print("Translations applied!")
