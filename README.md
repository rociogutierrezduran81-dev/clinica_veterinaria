# Clínica Veterinaria 🐾

Aplicación web CRUD desarrollada con Flask y MariaDB para gestionar una clínica veterinaria.

## Tecnologías utilizadas
- **Backend**: Python 3 + Flask
- **Base de datos**: MariaDB
- **Frontend**: HTML + Bootstrap 5
- **Entorno**: 2 máquinas virtuales (Ubuntu 24.04)

## Arquitectura
- **mvdb-server**: Servidor de base de datos MariaDB (192.168.x.x)
- **wed-server**: Servidor web Flask (192.168.x.x)

## Base de datos
5 tablas: propietarios, mascotas, veterinarios, citas, tratamientos

## Funcionalidades
- CRUD completo de propietarios y mascotas
- Búsqueda de mascotas por especie
- Dos usuarios de base de datos con diferentes permisos

## Instalación
1. Clonar el repositorio
2. Crear entorno virtual: `python3 -m venv venv`
3. Activar entorno: `source venv/bin/activate`
4. Instalar dependencias: `pip install flask pymysql`
5. Ejecutar: `python3 app.py`
