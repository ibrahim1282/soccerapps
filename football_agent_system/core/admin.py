from django.contrib import admin
from .models import User, Player, Agent, Club, Assignment

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    """
    Admin view for users with role filtering.
    """
    list_display = ('username', 'role', 'email')
    list_filter = ('role',)

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'age', 'club')
    search_fields = ('name', 'position')

@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact_email', 'license_number')

@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'league')

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ('player', 'agent', 'start_date')
    list_filter = ('start_date',)