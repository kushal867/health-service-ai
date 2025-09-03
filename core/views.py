from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .forms import SicknessQueryForm
from .models import SicknessQuery
from .ai_agent import get_medicine_suggestion

@login_required
def query_view(request):
    if request.method == "POST":
        form = SicknessQueryForm(request.POST)
        if form.is_valid():
            query = form.save(commit=False)
            query.user = request.user
            query.ai_suggestion = get_medicine_suggestion(query.symptoms)
            query.save()
            messages.success(request, 'Your query was submitted successfully.')
            return redirect('history')
        else:
            messages.error(request, 'Please fix the errors below and resubmit.')
    else:
        form = SicknessQueryForm()
    return render(request, "core/query.html", {"form": form})

@login_required
def history_view(request):
    queryset = SicknessQuery.objects.filter(user=request.user).order_by('-created_at')
    paginator = Paginator(queryset, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, "core/history.html", {"page_obj": page_obj})
