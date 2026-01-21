from django.db import models

# Create your models here.

class Usermanager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_active=1)

class User(models.Model):
    id = models.AutoField(primary_key=True, db_column='ID')
    name = models.CharField(max_length=100, db_column='NAME')
    mail = models.EmailField(unique=True, db_column='MAIL')
    phone = models.CharField(max_length=20, db_column='PHONE')
    is_active = models.IntegerField(default=1, db_column='IS_ACTIVE')

    objects = Usermanager()
    all_objects = models.Manager()

    class Meta:
        db_table = 'DAPPER_USERS'

    def delete(self):
        self.is_active = 0
        self.save()

    def __str__(self):
        return self.name
