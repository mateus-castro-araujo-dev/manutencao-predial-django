from django.db import models

class Manutencao(models.Model):
    local = models.CharField(max_length=100)
    descricao = models.TextField()
    status = models.CharField(max_length=50)
    data = models.DateField()

    def __str__(self):
        return self.local

