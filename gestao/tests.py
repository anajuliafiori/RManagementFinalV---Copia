from django.test import TestCase
from .models import Tarefa, Robo, Pecas
from django.core.exceptions import ValidationError

class TarefaTestCase(TestCase):
    def setUp(self):
        self.tarefa = Tarefa.objects.create(
            descricao="realizar urgente",
            prioridade="alta",
            status="a_fazer",
        )

    def test_criar_tarefa(self):
        tarefa = self.tarefa
        self.assertEqual(tarefa.descricao, "realizar urgente")
        self.assertEqual(tarefa.prioridade, "alta")
        self.assertEqual(tarefa.status, "a_fazer")
    


class RoboTestCase(TestCase):
    def setUp(self):
        self.robo = Robo.objects.create(
            nome="Robo First",
            temporada="Reefscap",
            descricao="Um robo muito legal e eficiente."
        )

    def test_criar_robo(self):
        robo = self.robo
        self.assertEqual(robo.nome, "Robo First")
        self.assertEqual(robo.temporada, "Reefscap")
        self.assertEqual(robo.descricao, "Um robo muito legal e eficiente.")
    
    def test_robo_unico(self):
        with self.assertRaises(Exception):
            Robo.objects.create(
                nome="Robo First",
                temporada="Crescendo",
                descricao="Um robo eficiente e completo."
            )

class PecasTestCase(TestCase):
    def setUp(self):
        self.pecas = Pecas.objects.create(
            nome="Controlador",
            codigo="P100",
            descricao="Uma peca utilizada para manipular e controlar os movimentos do robo."
        )

    def test_criar_pecas(self):
        pecas = self.pecas
        self.assertEqual(pecas.nome, "Controlador")
        self.assertEqual(pecas.codigo, "P100")
        self.assertEqual(pecas.descricao, "Uma peca utilizada para manipular e controlar os movimentos do robo.")
    
    def test_pecas_unica(self):
        with self.assertRaises(Exception):
            Pecas.objects.create(
                nome="Redutor",
                codigo="P100",
                descricao="Dimnui a velocidade de rotacao e a forca do motor."
            )
        
