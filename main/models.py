from django.db import models


class Project(models.Model):
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name


class Client(models.Model):
    image = models.ImageField(upload_to='clients/', blank=True, null=True)
    name = models.CharField(max_length=100)
    description = models.TextField()
    designation = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Contact(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    mobile = models.CharField(max_length=15)
    city = models.CharField(max_length=50)

    def __str__(self):
        return self.full_name


class Newsletter(models.Model):
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.email
