# Landing page Django - Empresa de gaseosas

## 1) Crear entorno virtual e instalar dependencias

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

## 2) Migraciones y usuario administrador

```powershell
python manage.py migrate
python manage.py createsuperuser
```

## 3) Cargar las 6 secciones base

```powershell
python manage.py seed_landing
```

## 4) Ejecutar proyecto

```powershell
python manage.py runserver
```

## Rutas principales

- Landing: `http://127.0.0.1:8000/`
- Login usuario: `http://127.0.0.1:8000/cuentas/login/`
- Panel privado: `http://127.0.0.1:8000/panel/`
- Admin Django: `http://127.0.0.1:8000/admin/`

## Editar contenido

Desde admin:
- `Landing > Sections`: cambiar textos, orden e imagenes
