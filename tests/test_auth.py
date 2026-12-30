def test_account_create(client):
    response = client.post('/users/account_create', json={
        'name': 'Usuario Teste',
        'email': 'novo@teste.com',
        'password': '12345678'
    })

    assert response.status_code == 201

def test_account_create_duplicate_email(client):
    user_data = {
        'name': 'Usuario Teste',
        'email': 'duplicado@teste.com',
        'password': '12345678'
    }

    client.post('/users/account_create', json=user_data)

    response = client.post('/users/account_create', json=user_data)

    assert response.status_code == 400

def test_login_success(client, create_user):
    create_user(
        'Usuario Teste',
        'login@teste.com',
        '12345678',
        'cliente'
    )

    response = client.post('/auth/login', json={
        'email': 'login@teste.com',
        'senha': '12345678'
    })

    print(response.json())

    assert response.status_code == 200
    assert 'access_token' in response.json()

def test_login_wrong_password(client, create_user):
    create_user(
        'Usuario Teste',
        'senha@teste.com',
        '12345678',
        'cliente'
    )

    response = client.post('/auth/login', json={
        'email': 'senha@teste.com',
        'senha': 'senhaerrada'
    })

    assert response.status_code == 401

def test_protected_route_without_token(client):
    response = client.get('/users/me')

    assert response.status_code == 401