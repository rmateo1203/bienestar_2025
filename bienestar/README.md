# Bienestar - Plataforma de Videos Tutoriales (Django)

Plataforma 100% administrable para gestionar hospitales, departamentos y videos tutoriales de operaciones/curaciones para residentes, pasantes, internistas, etc., multi-hospital en toda la República Mexicana.

## Características
- Usuarios con roles (Administrador, Residente, Interno, etc.)
- Gestión de Estados, Hospitales y Departamentos
- Tutoriales por tipo de operación, con archivos de video e imágenes
- Progreso de reproducción por usuario
- API REST (DRF) con documentación OpenAPI (drf-spectacular)
- Arquitectura escalable, configuración por entornos, Docker + Postgres + Redis

## Estructura
- `bienestar/` proyecto Django (urls, settings)
- Apps: `users`, `hospitals`, `videos`, `learning`, `audit`, `api`, `core`
- Settings modulares: `bienestar/settings/{base,local,production}.py`

## Requisitos
- Python 3.13, pip
- (Opcional) Docker y docker-compose

## Configuración (local)
1. Crear entorno virtual e instalar dependencias:
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```
2. Variables de entorno:
```bash
cp .env.example .env
```
3. Migraciones:
```bash
python manage.py migrate
```
4. Superusuario:
```bash
python manage.py createsuperuser
```
5. Ejecutar:
```bash
python manage.py runserver
```
- Admin: `/admin/`
- API docs: `/api/docs/`

## Docker
```bash
docker compose up --build
```

## Notas de escalabilidad
- Separación por apps y dominios: usuarios, hospitales, videos
- Configuración por entorno y variables en `.env`
- WhiteNoise para estáticos; se puede migrar a S3/CloudFront
- Celery + Redis para tareas asíncronas (transcodificación, thumbnails)
- Base de datos Postgres en producción (ver `docker-compose.yml`)