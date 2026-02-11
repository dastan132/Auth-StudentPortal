from django.db import models

class IDCard(models.Model):
    card_number = models.CharField(max_length=20, unique=True)
    
    def __str__(self):
        return self.card_number
    
    class Meta:
        verbose_name = "ID Card"
        verbose_name_plural = "ID Cards"

class Subject(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class ClassRoom(models.Model):
    name = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Classroom"

class Student(models.Model):
    name = models.CharField(max_length=100)
    id_card = models.OneToOneField(
        IDCard, 
        on_delete=models.CASCADE,
        related_name='student'
    )
    classroom = models.ForeignKey(
        ClassRoom, 
        on_delete=models.CASCADE,
        related_name='students'
    )
    subjects = models.ManyToManyField(
        Subject, 
        related_name='students',
        blank=True
    )
    
    def __str__(self): 
        return self.name