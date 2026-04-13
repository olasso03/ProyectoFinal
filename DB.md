
## Base de datos

### Tabla: workshops

```sql
CREATE TABLE workshops (
    id INTEGER PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    date DATE NOT NULL,
    time TIME NOT NULL,
    location VARCHAR(255) NOT NULL,
    category VARCHAR(100) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Tabla: registrations

```sql
CREATE TABLE registrations (
    id INTEGER PRIMARY KEY,
    workshop_id INTEGER NOT NULL,
    student_name VARCHAR(255) NOT NULL,
    student_email VARCHAR(255) NOT NULL,
    student_phone VARCHAR(20),
    registered_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (workshop_id) REFERENCES workshops(id),
    UNIQUE(workshop_id, student_email)
);

```

```sql


INSERT INTO workshops (name, description, date, time, location, category, created_at, updated_at) VALUES
  ('Python para Principiantes', 'Introducción a la programación con Python desde cero', '2026-05-10', '10:00:00', 'Sala 101 - Bloque A', 'tecnología', NOW(), NOW()),
  ('Crea tu Marca Personal', 'Estrategias para emprendedores que quieren destacar en el mercado', '2026-05-24', '15:00:00', 'Auditorio Central', 'emprendimiento', NOW(), NOW());

-- registrations (asume que los workshops insertados tienen id 1 y 2)
INSERT INTO registrations (workshop_id, student_name, student_email, student_phone, registered_at) VALUES
  (1, 'Laura Gómez', 'laura.gomez@email.com', '3001234567', NOW()),
  (2, 'Carlos Martínez', 'carlos.martinez@email.com', '3119876543', NOW());
```

---
