import os
import secrets
import tempfile
import unittest

class SecurityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        os.environ["ENGELYURT_DATABASE"] = os.path.join(cls.tmp.name, "test.db")
        os.environ["ENGELYURT_SECRET_KEY"] = secrets.token_urlsafe(48)
        cls.admin_password = secrets.token_urlsafe(32)
        os.environ["ENGELYURT_ADMIN_PASSWORD"] = cls.admin_password
        os.environ["ENGELYURT_LOCAL_HTTP"] = "1"
        import app
        cls.module = app
        app.app.config["TESTING"] = True

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_anonymous_quiz_requires_login(self):
        client = self.module.app.test_client()
        self.assertEqual(client.get("/api/quiz/questions").status_code, 401)
        self.assertEqual(client.post("/api/quiz/submit", json={}).status_code, 401)

    def test_student_password_hash_and_logout(self):
        client = self.module.app.test_client()
        password = secrets.token_urlsafe(24)
        data = dict(student_name="Synthetic Student", class_name="9-А",
                    phone_number="TEST-001", student_login="synthetic001",
                    student_password=password, device_token="synthetic-device")
        self.assertEqual(client.post("/api/student/register", json=data).status_code, 200)
        with self.module.get_db() as db:
            value = db.execute("SELECT student_password FROM registered_students WHERE student_login = ?", ("synthetic001",)).fetchone()[0]
        self.assertNotEqual(value, password)
        self.assertEqual(client.get("/api/student/me").status_code, 200)
        self.assertEqual(client.post("/api/student/logout").status_code, 200)
        self.assertEqual(client.get("/api/student/me").status_code, 401)
        self.assertEqual(client.post("/api/student/login", json={"login":"synthetic001","password":password}).status_code, 200)
        self.assertEqual(client.get("/api/quiz/questions").status_code, 200)

    def test_admin_response_excludes_passwords(self):
        client = self.module.app.test_client()
        self.assertEqual(client.post("/api/admin/login", json={"username":"superadmin","password":self.admin_password}).status_code, 200)
        response = client.get("/api/admin/registered-students")
        self.assertEqual(response.status_code, 200)
        for row in response.json:
            self.assertNotIn("student_password", row)

if __name__ == "__main__":
    unittest.main()
