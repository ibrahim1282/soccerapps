from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.db.models import Q
from django.http import HttpResponse
from django.core.cache import cache
import csv
from .models import Player, Agent, Club, Assignment, User
from .forms import CustomUserCreationForm, PlayerForm, AgentForm, ClubForm, AssignmentForm

def register(request):
    """
    View for user registration.
    """
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'core/register.html', {'form': form})

@login_required
def dashboard(request):
    """
    Role-based dashboard with cached summaries for performance.
    """
    cache_key = f'dashboard_{request.user.id}'
    data = cache.get(cache_key)
    if not data:
        if request.user.role == 'admin':
            data = {
                'total_players': Player.objects.count(),
                'total_agents': Agent.objects.count(),
                'total_clubs': Club.objects.count(),
                'recent_assignments': Assignment.objects.order_by('-created_at')[:5],
            }
        elif request.user.role == 'agent':
            data = {'assignments': Assignment.objects.filter(agent=request.user.agent_profile)}
        elif request.user.role == 'player':
            data = {'assignments': Assignment.objects.filter(player=request.user.player_profile)}
        elif request.user.role == 'club_manager':
            club = request.user.club_profile
            data = {'club': club, 'players': Player.objects.filter(club=club)}
        cache.set(cache_key, data, 300)  # Cache for 5 minutes
    return render(request, 'core/dashboard.html', data)

class PlayerListView(LoginRequiredMixin, ListView):
    """
    List view for players with search and pagination.
    """
    model = Player
    template_name = 'core/player_list.html'
    context_object_name = 'players'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset().select_related('club')
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(Q(name__icontains=query) | Q(position__icontains=query))
        # Role-based filtering
        if self.request.user.role == 'club_manager':
            queryset = queryset.filter(club=self.request.user.club_profile)
        return queryset

class PlayerCreateView(LoginRequiredMixin, CreateView):
    model = Player
    form_class = PlayerForm
    template_name = 'core/player_form.html'
    success_url = '/players/'

    def form_valid(self, form):
        if self.request.user.role not in ['admin', 'club_manager']:
            return redirect('dashboard')  # Permission check
        return super().form_valid(form)

class PlayerUpdateView(LoginRequiredMixin, UpdateView):
    model = Player
    form_class = PlayerForm
    template_name = 'core/player_form.html'
    success_url = '/players/'

class PlayerDeleteView(LoginRequiredMixin, DeleteView):
    model = Player
    success_url = '/players/'

class AgentListView(LoginRequiredMixin, ListView):
    model = Agent
    template_name = 'core/agent_list.html'
    context_object_name = 'agents'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(Q(name__icontains=query) | Q(license_number__icontains=query))
        return queryset

class AgentCreateView(LoginRequiredMixin, CreateView):
    """
    Create view for agents, restricted to admins.
    """
    model = Agent
    form_class = AgentForm
    template_name = 'core/agent_form.html'
    success_url = '/agents/'

    def form_valid(self, form):
        if self.request.user.role != 'admin':
            return redirect('dashboard')
        return super().form_valid(form)

class AgentUpdateView(LoginRequiredMixin, UpdateView):
    """
    Update view for agents.
    """
    model = Agent
    form_class = AgentForm
    template_name = 'core/agent_form.html'
    success_url = '/agents/'

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if request.user.role != 'admin' and request.user != obj.user:
            return redirect('dashboard')
        return super().dispatch(request, *args, **kwargs)

class AgentDeleteView(LoginRequiredMixin, DeleteView):
    """
    Delete view for agents, with confirmation.
    """
    model = Agent
    success_url = '/agents/'

    def dispatch(self, request, *args, **kwargs):
        if request.user.role != 'admin':
            return redirect('dashboard')
        return super().dispatch(request, *args, **kwargs)

class ClubListView(LoginRequiredMixin, ListView):
    model = Club
    template_name = 'core/club_list.html'
    context_object_name = 'clubs'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(Q(name__icontains=query) | Q(league__icontains=query))
        if self.request.user.role == 'club_manager':
            queryset = queryset.filter(user=self.request.user)
        return queryset

class ClubCreateView(LoginRequiredMixin, CreateView):
    """
    Create view for clubs, restricted to admins or club managers.
    """
    model = Club
    form_class = ClubForm
    template_name = 'core/club_form.html'
    success_url = '/clubs/'

    def form_valid(self, form):
        if self.request.user.role not in ['admin', 'club_manager']:
            return redirect('dashboard')
        return super().form_valid(form)

class ClubUpdateView(LoginRequiredMixin, UpdateView):
    """
    Update view for clubs.
    """
    model = Club
    form_class = ClubForm
    template_name = 'core/club_form.html'
    success_url = '/clubs/'

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if request.user.role != 'admin' and request.user != obj.user:
            return redirect('dashboard')
        return super().dispatch(request, *args, **kwargs)

class ClubDeleteView(LoginRequiredMixin, DeleteView):
    """
    Delete view for clubs.
    """
    model = Club
    success_url = '/clubs/'

    def dispatch(self, request, *args, **kwargs):
        if request.user.role != 'admin':
            return redirect('dashboard')
        return super().dispatch(request, *args, **kwargs)

class AssignmentListView(LoginRequiredMixin, ListView):
    model = Assignment
    template_name = 'core/assignment_list.html'
    context_object_name = 'assignments'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset().select_related('player', 'agent')
        if self.request.user.role == 'agent':
            queryset = queryset.filter(agent=self.request.user.agent_profile)
        elif self.request.user.role == 'player':
            queryset = queryset.filter(player=self.request.user.player_profile)
        return queryset

class AssignmentCreateView(LoginRequiredMixin, CreateView):
    model = Assignment
    form_class = AssignmentForm
    template_name = 'core/assignment_form.html'
    success_url = '/assignments/'

    def form_valid(self, form):
        if self.request.user.role not in ['admin', 'agent']:
            return redirect('dashboard')
        return super().form_valid(form)

class AssignmentUpdateView(LoginRequiredMixin, UpdateView):
    """
    Update view for assignments.
    """
    model = Assignment
    form_class = AssignmentForm
    template_name = 'core/assignment_form.html'
    success_url = '/assignments/'

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if request.user.role != 'admin' and request.user.agent_profile != obj.agent:
            return redirect('dashboard')
        return super().dispatch(request, *args, **kwargs)

class AssignmentDeleteView(LoginRequiredMixin, DeleteView):
    """
    Delete view for assignments.
    """
    model = Assignment
    success_url = '/assignments/'

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if request.user.role != 'admin' and request.user.agent_profile != obj.agent:
            return redirect('dashboard')
        return super().dispatch(request, *args, **kwargs)

@login_required
def export_players_csv(request):
    """
    Export players to CSV for reporting.
    """
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="players.csv"'
    writer = csv.writer(response)
    writer.writerow(['Name', 'Position', 'Age', 'Club'])
    for player in Player.objects.all():
        writer.writerow([player.name, player.position, player.age, player.club.name if player.club else 'None'])
    return response

@login_required
def club_players(request, club_id):
    """
    View players for a specific club, accessible to club managers.
    """
    club = get_object_or_404(Club, pk=club_id)
    if request.user.role != 'admin' and request.user != club.user:
        return redirect('dashboard')
    players = Player.objects.filter(club=club)
    return render(request, 'core/club_players.html', {'club': club, 'players': players})

