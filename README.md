# Hola, 2027

Página de Año Nuevo con dedicatoria, cuenta regresiva y mensajes privados.

## Alojamiento
La versión completa requiere Python/Flask y almacenamiento persistente para SQLite. GitHub Pages solo sirve HTML y no procesa mensajes. Desplegar el Dockerfile en un alojamiento HTTPS con volumen persistente montado en /data, puerto 8080 y las siguientes variables secretas:
- SESSION_SECRET: valor aleatorio largo.
- ADMIN_PASSWORD_HASH: hash generado con Werkzeug.
- DATABASE_PATH: /data/messages.sqlite3.

Instalar requirements.txt y generar los secretos localmente:
```sh
python -c "import secrets; print(secrets.token_hex(32))"
python -c "from getpass import getpass; from werkzeug.security import generate_password_hash; print(generate_password_hash(getpass()))"
```
No subir contraseñas ni bases de datos al repositorio. Configurar los secretos en el proveedor de alojamiento. Acceder a /admin para revisar mensajes. Las cookies de sesión requieren HTTPS. Hacer copias de seguridad del volumen. No usar un disco efímero.

La página y el backend deben servirse desde el mismo origen. El sitio estático de GitHub Pages no admite el formulario funcional. El despliegue completo y las pruebas de extremo a extremo están pendientes.
