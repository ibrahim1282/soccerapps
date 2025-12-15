from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail

class User(AbstractUser):
    """
    Custom user model with roles for authentication and access control.
    """
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('agent', 'Agent'),
        ('player', 'Player'),
        ('club_manager', 'Club Manager'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='player')
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='custom_user_groups',
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='custom_user_permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions',
    )

    def __str__(self):
        return self.username

class Player(models.Model):
    """
    Model for football players, including profile details.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True, related_name='player_profile')
    name = models.CharField(max_length=255)
    position = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    stats = models.JSONField(default=dict)  # e.g., {'goals': 10, 'assists': 5}
    contract_status = models.CharField(max_length=100, default='Active')
    profile_image = models.ImageField(upload_to='players/', blank=True, null=True)
    club = models.ForeignKey('Club', on_delete=models.SET_NULL, null=True, blank=True, related_name='players')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

@receiver(post_save, sender=User)
def create_player_profile(sender, instance, created, **kwargs):
    """
    Signal to auto-create player profile if role is 'player'.
    """
    if created and instance.role == 'player':
        Player.objects.create(user=instance, name=instance.username, age=18)  # Defaults; update later

class Agent(models.Model):
    """
    Model for agents managing players.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True, related_name='agent_profile')
    name = models.CharField(max_length=255)
    contact_email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    license_number = models.CharField(max_length=100)
    experience_years = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

@receiver(post_save, sender=User)
def create_agent_profile(sender, instance, created, **kwargs):
    if created and instance.role == 'agent':
        Agent.objects.create(user=instance, name=instance.username, contact_email=instance.email, license_number='TEMP')

class Club(models.Model):
    """
    Model for football clubs.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True, related_name='club_profile')  # For club_manager role
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    league = models.CharField(max_length=100)
    founded_year = models.PositiveIntegerField()
    manager_name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

@receiver(post_save, sender=User)
def create_club_profile(sender, instance, created, **kwargs):
    if created and instance.role == 'club_manager':
        Club.objects.create(user=instance, name='Temp Club', location='Sierra Leone', league='Premier', founded_year=2000, manager_name=instance.username)

class Assignment(models.Model):
    """
    Model for assigning agents to players.
    """
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='assignments')
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE, related_name='assignments')
    start_date = models.DateField(default=timezone.now)
    end_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.agent.name} assigned to {self.player.name}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Send email notification
        send_mail(
            'New Assignment',
            f'You have been assigned to {self.player.name}.',
            'from@example.com',
            [self.agent.contact_email],
            fail_silently=False,
        )
        