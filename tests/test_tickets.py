def test_create_ticket(client, cliente_token):
    response = client.post('/tickets', json={
        'title': 'Problema no computador',
        'description': 'Computador não está ligando.',
        'priority': 'alta'
    }, headers={
        'Authorization': f'Bearer {cliente_token}'
    })

    assert response.status_code == 201

def test_client_only_sees_own_tickets(client, cliente_token):
    client.post('/tickets', json={
        'title': 'Meu ticket',
        'description': 'Problema no computador.',
        'priority': 'alta'
    }, headers={
        'Authorization': f'Bearer {cliente_token}'
    })

    response = client.get('/tickets', headers={
        'Authorization': f'Bearer {cliente_token}'
    })

    assert response.status_code == 200
    assert len(response.json()) == 1

def test_client_cannot_access_another_ticket(client, create_user, cliente_token):
    create_user(
        'Outro Cliente',
        'outro@teste.com',
        '12345678',
        'cliente'
    )

    login_response = client.post('/auth/login', json={
        'email': 'outro@teste.com',
        'senha': '12345678'
    })

    outro_token = login_response.json()['access_token']

    ticket_response = client.post('/tickets', json={
        'title': 'Ticket de outro cliente',
        'description': 'Problema no computador.',
        'priority': 'alta'
    }, headers={
        'Authorization': f'Bearer {cliente_token}'
    })

    ticket_id = ticket_response.json()['id']

    response = client.get(f'/tickets/{ticket_id}', headers={
        'Authorization': f'Bearer {outro_token}'
    })

    assert response.status_code == 403

def test_ticket_not_found(client, cliente_token):
    response = client.get('/tickets/9999', headers={
        'Authorization': f'Bearer {cliente_token}'
    })

    assert response.status_code == 404

def test_technician_changes_ticket_status(client, cliente_token, tecnico_token):
    ticket_response = client.post('/tickets', json={
        'title': 'Problema no computador',
        'description': 'Computador não liga.',
        'priority': 'alta'
    }, headers={
        'Authorization': f'Bearer {cliente_token}'
    })

    ticket_id = ticket_response.json()['id']

    response = client.patch(f'/tickets/{ticket_id}', json={
        'status': 'em_andamento'
    }, headers={
        'Authorization': f'Bearer {tecnico_token}'
    })

    assert response.status_code == 200
    assert response.json()['status'] == 'em_andamento'

def test_client_cannot_change_ticket_status(client, cliente_token):
    ticket_response = client.post('/tickets', json={
        'title': 'Problema no computador',
        'description': 'Computador não liga.',
        'priority': 'alta'
    }, headers={
        'Authorization': f'Bearer {cliente_token}'
    })

    ticket_id = ticket_response.json()['id']

    response = client.patch(f'/tickets/{ticket_id}', json={
        'status': 'em_andamento'
    }, headers={
        'Authorization': f'Bearer {cliente_token}'
    })

    assert response.status_code == 403

def test_only_admin_can_delete_ticket(client, cliente_token, tecnico_token, admin_token):
    ticket_response = client.post('/tickets', json={
        'title': 'Problema no computador',
        'description': 'Computador não liga.',
        'priority': 'alta'
    }, headers={
        'Authorization': f'Bearer {cliente_token}'
    })

    ticket_id = ticket_response.json()['id']

    technician_response = client.delete(
        f'/tickets/{ticket_id}',
        headers={'Authorization': f'Bearer {tecnico_token}'}
    )

    assert technician_response.status_code == 403

    admin_response = client.delete(
        f'/tickets/{ticket_id}',
        headers={'Authorization': f'Bearer {admin_token}'}
    )

    assert admin_response.status_code == 204