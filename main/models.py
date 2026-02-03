from django.db import models

class Plat(models.Model):
    nom = models.CharField(max_length=100)
    prix = models.PositiveIntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='plats/', blank=True, null=True)
    populaire = models.BooleanField(default=False)

    def __str__(self):
        return self.nom
