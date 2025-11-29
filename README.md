# QuickTickets  - Servicio para registrar tickets de soporte

## Requisitos Previos

- Docker Desktop
- Docker Compose
- Git
- Terminal/CMD

## Estructura del Proyecto

````
quicktickets/
├── docker-compose.yml
├── nginx/
│   └── nginx.conf
│── Dockerfile
│── requirements.txt
│── app.py
└── README.md
````

## Instalación y Ejecución

### 1. Clonar el Repositorio

```bash
git clone https://github.com/AlecANL/quicktickets.git
cd quicktickets
```

### 2. Levantar el contenedor

```bash
docker compose up -d
```

### 2.1 Levantar 3 instancias del API REST (opcional)

```bash
docker compose up -d --scale api=3
```

Este comando creará y iniciará:
- Servicio NGINX (balanceador) en puerto 80
- Una instancia del API REST

### 3. Verificar que los Servicios Estén Activos

```bash
docker compose ps
```
## Uso del Sistema

### Registrar ticket

```bash
curl -X POST http://127.0.0.1:8080/api/v1/tickets
  -H "Content-Type: application/json"
  -d '{
      "id": 1,
      "subject": "Prueba 1",
      "priority": 1,
      "description": "Prueba"
  }'
```

### Respuesta Esperada

```json
{
  "ID": "8fb004a6-1d23-41cf-842b-df9bb3db2123",
  "ID_balancer": "d1d63cf076ed",
  "client_id": 1,
  "description": "Prueba",
  "priority": 1,
  "subject": "Prueba 1"
}
```

### Obtener lista de tickets registrados

```bash
curl -X GET http://127.0.0.1:8080/api/v1/tickets
```

### Respuesta Esperada

```json
[
  {
    "client_id": 1,
    "description": "Prueba",
    "priority": 1,
    "subject": "Prueba 1"
  }
]
```


### Obtener ticket por ID

```bash
curl -X GET http://127.0.0.1:8080/api/v1/tickets/1
```

### Respuesta Esperada

```json
{
  "ID": "7100a997-5350-4365-be2b-b425951c05e4",
  "ID_balancer": "d1d63cf076ed",
  "client_id": 1,
  "description": "Prueba",
  "priority": 1,
  "subject": "Prueba 1"
}
```