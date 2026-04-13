import pytest
from app import create_app, db

ADMIN_TOKEN = "12345"
INVALID_TOKEN = "wrong-token"

@pytest.fixture
def app():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
    })
    with app.app_context():
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

# ============= TESTS DE AUTENTICACION =============

def test_admin_token_valid(client):
    response = client.post("/workshops",
        json={
            "name": "Test", "description": "desc",
            "date": "2026-05-01", "time": "10:00",
            "location": "Sala 1", "category": "tecnologia"
        },
        headers={"Authorization": ADMIN_TOKEN}
    )
    assert response.status_code == 201

def test_admin_token_invalid(client):
    response = client.post("/workshops",
        json={
            "name": "Test", "description": "desc",
            "date": "2026-05-01", "time": "10:00",
            "location": "Sala 1", "category": "tecnologia"
        },
        headers={"Authorization": INVALID_TOKEN}
    )
    assert response.status_code == 401

def test_no_token_returns_401(client):
    response = client.post("/workshops",
        json={
            "name": "Test", "description": "desc",
            "date": "2026-05-01", "time": "10:00",
            "location": "Sala 1", "category": "tecnologia"
        }
    )
    assert response.status_code == 401

# ============= TESTS DE GET WORKSHOPS =============

def test_get_workshops_empty(client):
    response = client.get("/workshops")
    assert response.status_code == 200
    assert response.get_json() == []

def test_get_workshops_with_data(client):
    client.post("/workshops",
        json={
            "name": "Python Avanzado", "description": "Aprende Python",
            "date": "2026-05-15", "time": "14:00",
            "location": "Sala 101", "category": "tecnologia"
        },
        headers={"Authorization": ADMIN_TOKEN}
    )
    response = client.get("/workshops")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 1
    assert data[0]["name"] == "Python Avanzado"

def test_get_workshop_by_id(client):
    create = client.post("/workshops",
        json={
            "name": "Tecnologia Web", "description": "Desarrollo web",
            "date": "2026-06-10", "time": "10:00",
            "location": "Sala 202", "category": "tecnologia"
        },
        headers={"Authorization": ADMIN_TOKEN}
    )
    wid = create.get_json()["workshop"]["id"]
    response = client.get(f"/workshops/{wid}")
    assert response.status_code == 200
    assert response.get_json()["name"] == "Tecnologia Web"

def test_get_workshop_not_found(client):
    response = client.get("/workshops/999")
    assert response.status_code == 404

# ============= TESTS DE CREAR WORKSHOP =============

def test_create_workshop(client):
    response = client.post("/workshops",
        json={
            "name": "Emprendimiento Digital", "description": "Crea tu negocio",
            "date": "2026-07-20", "time": "15:00",
            "location": "Auditorio", "category": "emprendimiento"
        },
        headers={"Authorization": ADMIN_TOKEN}
    )
    assert response.status_code == 201
    assert response.get_json()["workshop"]["name"] == "Emprendimiento Digital"

def test_create_workshop_missing_fields(client):
    response = client.post("/workshops",
        json={"name": "Incompleto"},
        headers={"Authorization": ADMIN_TOKEN}
    )
    assert response.status_code == 400

# ============= TESTS DE ACTUALIZAR WORKSHOP =============

def test_update_workshop(client):
    create = client.post("/workshops",
        json={
            "name": "Original", "description": "desc",
            "date": "2026-09-10", "time": "09:00",
            "location": "Sala 1", "category": "habilidades blandas"
        },
        headers={"Authorization": ADMIN_TOKEN}
    )
    wid = create.get_json()["workshop"]["id"]
    response = client.put(f"/workshops/{wid}",
        json={"name": "Actualizado"},
        headers={"Authorization": ADMIN_TOKEN}
    )
    assert response.status_code == 200
    assert response.get_json()["workshop"]["name"] == "Actualizado"

def test_update_workshop_not_found(client):
    response = client.put("/workshops/999",
        json={"name": "X"},
        headers={"Authorization": ADMIN_TOKEN}
    )
    assert response.status_code == 404

# ============= TESTS DE ELIMINAR WORKSHOP =============

def test_delete_workshop(client):
    create = client.post("/workshops",
        json={
            "name": "A Eliminar", "description": "desc",
            "date": "2026-10-15", "time": "11:00",
            "location": "Sala 3", "category": "tecnologia"
        },
        headers={"Authorization": ADMIN_TOKEN}
    )
    wid = create.get_json()["workshop"]["id"]
    response = client.delete(f"/workshops/{wid}", headers={"Authorization": ADMIN_TOKEN})
    assert response.status_code == 200
    assert client.get(f"/workshops/{wid}").status_code == 404

def test_delete_workshop_not_found(client):
    response = client.delete("/workshops/999", headers={"Authorization": ADMIN_TOKEN})
    assert response.status_code == 404

# ============= TESTS DE REGISTRO =============

def test_register_to_workshop(client):
    create = client.post("/workshops",
        json={
            "name": "Taller Registro", "description": "para inscribirse",
            "date": "2026-11-20", "time": "16:00",
            "location": "Sala 4", "category": "emprendimiento"
        },
        headers={"Authorization": ADMIN_TOKEN}
    )
    wid = create.get_json()["workshop"]["id"]
    response = client.post(f"/workshops/{wid}/register",
        json={
            "student_name": "Juan Perez",
            "student_email": "juan@example.com",
            "student_phone": "123456789"
        }
    )
    assert response.status_code == 201
    assert response.get_json()["registration"]["student_name"] == "Juan Perez"

def test_register_duplicate(client):
    create = client.post("/workshops",
        json={
            "name": "Taller Dup", "description": "desc",
            "date": "2026-12-01", "time": "13:00",
            "location": "Sala 5", "category": "tecnologia"
        },
        headers={"Authorization": ADMIN_TOKEN}
    )
    wid = create.get_json()["workshop"]["id"]
    client.post(f"/workshops/{wid}/register",
        json={"student_name": "Maria", "student_email": "maria@example.com"}
    )
    response = client.post(f"/workshops/{wid}/register",
        json={"student_name": "Maria", "student_email": "maria@example.com"}
    )
    assert response.status_code == 409

def test_register_missing_fields(client):
    create = client.post("/workshops",
        json={
            "name": "Taller Prueba", "description": "desc",
            "date": "2026-12-10", "time": "10:00",
            "location": "Sala 6", "category": "tecnologia"
        },
        headers={"Authorization": ADMIN_TOKEN}
    )
    wid = create.get_json()["workshop"]["id"]
    response = client.post(f"/workshops/{wid}/register",
        json={"student_name": "Carlos"}
    )
    assert response.status_code == 400

# ============= HEALTH CHECK =============

def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "API activa"
