from django.db import models

# Create your models here.
class userinfo(models.Model):
    username=models.CharField(max_length=100, primary_key=True)
    password=models.CharField(max_length=100)
    mobile=models.BigIntegerField(unique=True)

    created_at=models.DateField(auto_now=True)

    class Meta:
        db_table = 'userinfo'