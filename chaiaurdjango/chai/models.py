from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
# Create your models here.
class chaiVarity(models.Model):
    CHAI_TYPE_CHOICE = [
        ('black', 'Black Tea'),
        ('green', 'Green Tea'),
        ('herbal', 'Herbal Tea'),
        ('oolong', 'Oolong Tea'),
        ('white', 'White Tea'),
        ('chamomile', 'Chamomile Tea'),
        ('peppermint', 'Peppermint Tea'),
    ]
    name=models.CharField(max_length=100)
    image=models.ImageField(upload_to='chais/')
    date_added=models.DateTimeField(default=timezone.now)
    type=models.CharField(max_length=20, choices=CHAI_TYPE_CHOICE)
    description=models.TextField(default='')
    
    def __str__(self):
        return self.name
    
#one to many relationship
class Review(models.Model):
    chai=models.ForeignKey(chaiVarity, on_delete=models.CASCADE, related_name='reviews')
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    rating=models.IntegerField()
    comment=models.TextField()
    date_added=models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return f'Review of {self.chai.name} by {self.user.username}'
    
#many to many relationship
class Store(models.Model):
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=200)
    chai_varieties=models.ManyToManyField(chaiVarity, related_name='stores')

    def __str__(self):
        return self.name
    
#one to one relationship
class ChaiCertificate(models.Model):
    chai=models.OneToOneField(chaiVarity, on_delete=models.CASCADE, related_name='certificate')
    issued_by=models.CharField(max_length=100)
    issue_date=models.DateTimeField(default=timezone.now)
    certificate_number=models.CharField(max_length=100, unique=True, default='CERT-000')
    valid_until=models.DateTimeField()

    def __str__(self):
        return f'Certificate for {self.chai.name} issued by {self.issued_by}' 