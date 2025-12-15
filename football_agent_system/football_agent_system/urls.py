from django.contrib import admin
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from core.views import (
    AgentCreateView, AgentDeleteView, AgentListView, AgentUpdateView, AssignmentCreateView, AssignmentDeleteView, AssignmentListView, AssignmentUpdateView, ClubCreateView, ClubDeleteView, ClubListView, ClubUpdateView, register, dashboard, PlayerListView, PlayerCreateView, PlayerUpdateView, PlayerDeleteView,
    export_players_csv
)
# Note: Agent, Club, and Assignment views are defined in urls.py but not yet implemented in views.py
# Uncomment these imports when implementing those views
# from core.views import (
#     AgentListView, AgentCreateView, AgentUpdateView, AgentDeleteView,
#     ClubListView, ClubCreateView, ClubUpdateView, ClubDeleteView,
#     AssignmentListView, AssignmentCreateView, AssignmentUpdateView, AssignmentDeleteView,
# )

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', register, name='register'),
    path('login/', LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('', dashboard, name='dashboard'),
    path('players/', PlayerListView.as_view(), name='player_list'),
    path('players/create/', PlayerCreateView.as_view(), name='player_create'),
    path('players/<int:pk>/update/', PlayerUpdateView.as_view(), name='player_update'),
    path('players/<int:pk>/delete/', PlayerDeleteView.as_view(), name='player_delete'),
    # Agent, Club, Assignment routes - uncomment when views are implemented
    path('agents/', AgentListView.as_view(), name='agent_list'),
    path('agents/create/', AgentCreateView.as_view(), name='agent_create'),
    path('agents/<int:pk>/update/', AgentUpdateView.as_view(), name='agent_update'),
    path('agents/<int:pk>/delete/', AgentDeleteView.as_view(), name='agent_delete'),
    path('clubs/', ClubListView.as_view(), name='club_list'),
    path('clubs/create/', ClubCreateView.as_view(), name='club_create'),
    path('clubs/<int:pk>/update/', ClubUpdateView.as_view(), name='club_update'),
    path('clubs/<int:pk>/delete/', ClubDeleteView.as_view(), name='club_delete'),
    path('assignments/', AssignmentListView.as_view(), name='assignment_list'),
    path('assignments/create/', AssignmentCreateView.as_view(), name='assignment_create'),
    path('assignments/<int:pk>/update/', AssignmentUpdateView.as_view(), name='assignment_update'),
    path('assignments/<int:pk>/delete/', AssignmentDeleteView.as_view(), name='assignment_delete'),
    path('export/players/', export_players_csv, name='export_players'),
]