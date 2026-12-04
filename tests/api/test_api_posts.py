from utils import api_cliente


def test_get_post_existente():
    # Pedir el post con id 1
    respuesta = api_cliente.get("/posts/1")

    # Validar código de estado y estructura del JSON
    assert respuesta.status_code == 200
    post = respuesta.json()
    for campo in ["userId", "id", "title", "body"]:
        assert campo in post
    assert post["id"] == 1


def test_get_lista_posts():
    # Pedir la lista completa de posts
    respuesta = api_cliente.get("/posts")

    # Validar que devuelve una lista con 100 posts
    assert respuesta.status_code == 200
    posts = respuesta.json()
    assert isinstance(posts, list)
    assert len(posts) == 100


def test_get_post_inexistente():
    # Escenario de error: pedir un post que no existe
    respuesta = api_cliente.get("/posts/9999")

    # Validar que responde 404 y sin datos
    assert respuesta.status_code == 404
    assert respuesta.json() == {}


def test_crear_post():
    # Crear un post nuevo
    nuevo_post = {"title": "Prueba QA", "body": "Post creado desde pytest", "userId": 1}
    respuesta = api_cliente.post("/posts", nuevo_post)

    # Validar que se creó (201) y que devuelve los datos enviados con un id nuevo
    assert respuesta.status_code == 201
    creado = respuesta.json()
    assert "id" in creado
    assert creado["title"] == nuevo_post["title"]
    assert creado["userId"] == nuevo_post["userId"]


def test_eliminar_post():
    # Eliminar el post con id 1
    respuesta = api_cliente.delete("/posts/1")

    # Validar que la eliminación responde 200
    assert respuesta.status_code == 200


def test_post_y_su_autor_encadenados():
    # Petición 1: obtener un post y leer quién lo escribió
    respuesta_post = api_cliente.get("/posts/1")
    assert respuesta_post.status_code == 200
    id_autor = respuesta_post.json()["userId"]

    # Petición 2: usar ese dato para pedir el usuario autor
    respuesta_usuario = api_cliente.get(f"/users/{id_autor}")
    assert respuesta_usuario.status_code == 200
    usuario = respuesta_usuario.json()

    # Validar que el usuario devuelto es el autor y tiene datos válidos
    assert usuario["id"] == id_autor
    assert "@" in usuario["email"]