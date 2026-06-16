from django.db import models

#from django.db import models

class Aluno(models.Model):
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()
    nota = models.FloatField(default=0.0)

    def aprovado(self):
        return self.nota >= 7.0

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "idade": self.idade,
            "media": self.nota,
            "aprovado": self.aprovado(),
        }

    def __str__(self):
        return f"{self.nome} ({self.idade} anos)"
