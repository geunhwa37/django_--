from django.db import models

# Create your models here.
# AbstractUser : User 관련된 기본적인 필드를 제공
from django.contrib.auth.models import AbstractUser

# symmetrical=False 대칭이아니다??
# 내가 상대방을 팔로잉 했다고, 상대방이 나를 팔로우 한건 아니다.
class User(AbstractUser):
    followings = models.ManyToManyField(
        'self', symmetrical=False, related_name='followers'
    )