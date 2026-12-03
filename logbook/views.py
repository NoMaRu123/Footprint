from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import EntryForm


@login_required
def my_log(request):
    """Show the user's own entries, newest first, and a form to add one."""
    if request.method == "POST":
        form = EntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            return redirect("logbook:my_log")
    else:
        form = EntryForm()
    entries = request.user.entries.all()
    return render(request, "logbook/my_log.html", {"form": form, "entries": entries})
