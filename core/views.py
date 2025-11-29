from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from .models import Post

@staff_member_required
def admin_dashboard(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, "core/admin_dashboard.html", {"posts": posts})
