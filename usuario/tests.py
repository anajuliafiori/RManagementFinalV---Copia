from django.test import TestCase
from .models import Usuario
from django.core.exceptions import ValidationError


class UsuarioTestCase(TestCase):
    def setUp(self):
        self.usuario = Usuario.objects.create(
            nome="Mariana Scarpante Gonçalves",
            email="mariscarpante@gmail.com",
            funcao="Marketing",
            cargo="Mentor",
            senha="123456"
        )

    def test_criar_usuario(self):
        usuario = self.usuario
        self.assertEqual(usuario.nome, "Mariana Scarpante Gonçalves")
        self.assertEqual(usuario.email, "mariscarpante@gmail.com")
        self.assertEqual(usuario.funcao, "Marketing")
        self.assertEqual(usuario.cargo, "Mentor")
        self.assertEqual(usuario.senha, "123456")
    
    def test_email_unico(self):
        with self.assertRaises(Exception):
            Usuario.objects.create(
                nome="Valentina",
                email="mariscarpante@gmail.com",
                funcao="Marketing",
                cargo="Membro",
                senha="2345678"
            )