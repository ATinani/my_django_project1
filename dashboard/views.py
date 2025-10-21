from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required  # Ensures only logged-in users can see the dashboard
def dashboard_view(request):
    context = {
        'total_users': 150,
        'total_reports': 45,
        'new_messages': 10,
        'recent_activity': [
            {'user': 'John', 'action': 'Added a report', 'date': '2025-10-21'},
            {'user': 'Mary', 'action': 'Updated profile', 'date': '2025-10-20'},
        ],
    }
    return render(request, 'dashboard/dashboard.html', context)
