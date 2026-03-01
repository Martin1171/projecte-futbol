from django.db import models

# Create your models here.
class Equip(models.Model):
    nom = models.CharField(max_length=100)
    entrenador = models.CharField(max_length=100)
    any_fundacio = models.IntegerField()

    def __str__(self):
        return self.nom

class Jugador(models.Model):
    nom = models.CharField(max_length=100)
    equip = models.ForeignKey(Equip, on_delete=models.CASCADE)

    def __str__(self):
        return self.nom
