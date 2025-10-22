from django.db import models
from datetime import date

# Create your models here.
class Todo(models.Model):
    titulo = models.CharField(max_length=100, null=False, blank=False)
    data_de_criacao = models.DateTimeField(auto_now_add=True, null=False, blank=False)
    data_de_entrega = models.DateField(null=False, blank=False)
    data_finalizada = models.DateField(null=True)
    
    class Meta:
        ordering = ["data_de_entrega"]
        
        
    def mark_has_complete(self):
        if not self.data_finalizada:
            self.data_finalizada = date.today()
            self.save
            
