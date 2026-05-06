# PROYECTOCORTE2.
# LuxuryStay - Plataforma Distribuida de Reservas Hoteleras

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-D92C20?style=for-the-badge&logo=redis&logoColor=white)
![RabbitMQ](https://img.shields.io/badge/RabbitMQ-FF6600?style=for-the-badge&logo=rabbitmq&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

---

# LuxuryStay Experience

LuxuryStay es una plataforma distribuida de reservas hoteleras diseñada para gestionar habitaciones y reservas en tiempo real utilizando una arquitectura moderna y escalable.

El sistema fue desarrollado utilizando:

- FastAPI
- PostgreSQL
- Redis
- RabbitMQ
- Docker
- WebSockets
- TailwindCSS

La plataforma permite:

- Crear habitaciones hoteleras
- Realizar reservas
- Cancelar reservas
- Eliminar habitaciones
- Evitar reservas duplicadas mediante Redis
- Procesar eventos asíncronos con RabbitMQ
- Visualizar reservas dinámicamente en tiempo real

---

# Arquitectura del Sistema

```text
Frontend (HTML + TailwindCSS)
            │
            ▼
        API FastAPI
            │
 ┌──────────┼──────────┐
 ▼          ▼          ▼
Redis   PostgreSQL   RabbitMQ
                         │
                         ▼
                      Worker
