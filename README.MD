# TuPrimeraPaginaJimenez

Proyecto Django para gestión de libros, autores y categorías.

## Descripción

Esta aplicación permite:

- Agregar, modificar y eliminar libros.
- Agregar, modificar y eliminar autores.
- Agregar, modificar y eliminar categorías.

## Requisitos

- Python 3.11+
- Django 5.2.6
- Dependencias del archivo `requirements.txt`

## Instalación

1. Clonar el repositorio:

    ```bash
    git clone <url-del-repositorio>
    cd TuPrimeraPaginaJimenez
    ```

2. Crear y activar el entorno virtual:

    ```bash
    python -m venv env
    source env/Scripts/activate   # Windows
    # o
    source env/bin/activate       # Linux/Mac
    ```

3. Instalar dependencias:

    ```bash
    pip install -r requirements.txt
    ```

4. Aplicar migraciones:

    ```bash
    python manage.py migrate
    ```

5. Crear superusuario (opcional para acceder al admin):

    ```bash
    python manage.py createsuperuser
    ```

6. Ejecutar el servidor:

    ```bash
    python manage.py runserver
    ```

Abrir en el navegador: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

### Uso

Rutas principales:

/accounts/signup/ → Registro de usuarios.
/accounts/login/ → Login de usuarios.
/accounts/logout/ → Logout.
/accounts/profile/ → Ver perfil.
/accounts/profile/edit/ → Editar perfil.
/pages/lista-libros/ → Lista de libros.
/pages/lista-autores/ → Lista de autores.
/pages/lista-categorias/ → Lista de categorías.

### Acceso al admin

Usuario: ejimenez
Contraseña: ernestoj

### Licencia

Este proyecto está bajo licencia MIT.
