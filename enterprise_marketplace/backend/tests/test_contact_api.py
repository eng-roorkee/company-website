class TestContactAccess:
    payload = {"name": "Visitor", "email": "visitor@example.com", "message": "Hello"}

    def test_public_can_submit_message(self, client):
        assert client.post("/api/v1/contact", json=self.payload).status_code == 201

    def test_listing_messages_requires_admin(self, client):
        client.post("/api/v1/contact", json=self.payload)
        assert client.get("/api/v1/contact").status_code in (401, 403)

    def test_admin_can_list_messages(self, client, auth_header):
        client.post("/api/v1/contact", json=self.payload)
        resp = client.get("/api/v1/contact", headers=auth_header)
        assert resp.status_code == 200
        assert len(resp.json()) == 1
