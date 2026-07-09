# Hola Mundo - App Web + MySQL con Docker Compose

Aplicación web "Hola Mundo" escrita en **Python (Flask)** que se conecta a una
base de datos **MySQL**, orquestada con **Docker Compose**.

## Estructura del proyecto

```
.
├── docker-compose.yml
├── README.md
└── src/
    ├── app.py
    ├── Dockerfile
    └── requirements.txt
```

## Servicios

- **app**: servidor web Flask (Python), expuesto en el puerto `5000`.
- **db**: base de datos MySQL 8.0, expuesta en el puerto `3306`, con
  volumen persistente `db_data`.

## Cómo ejecutar

1. Tener Docker y Docker Compose instalados.
2. Desde la raíz del proyecto, ejecutar:

   ```bash
   docker compose up --build
   ```

3. Abrir el navegador en [http://localhost:5000](http://localhost:5000).
   La página mostrará "¡Hola Mundo!" junto con el nombre de la base de
   datos conectada y un contador de visitas almacenado en MySQL.

4. Para detener y eliminar los contenedores:

   ```bash
   docker compose down
   ```

   Para eliminar también el volumen de datos:

   ```bash
   docker compose down -v
   ```

## Variables de entorno (definidas en docker-compose.yml)

| Variable      | Descripción                  | Valor por defecto |
|---------------|-------------------------------|--------------------|
| DB_HOST       | Host del servicio MySQL       | db                 |
| DB_USER       | Usuario de la base de datos   | app_user           |
| DB_PASSWORD   | Contraseña del usuario        | app_password       |
| DB_NAME       | Nombre de la base de datos    | holamundo_db       |
