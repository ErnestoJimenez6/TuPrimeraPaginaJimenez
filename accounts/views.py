from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import PasswordChangeView
from .forms import SignUpForm, ProfileForm
from .models import Profile

def signup(request):
    if request.method=="POST":
        form=SignUpForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(
                request,
                user
            )
            return redirect('main:index')
    else:
        form=SignUpForm()
    return render(
        request,
        'accounts/signup.html',
        {'form':form}
    )

@login_required
def profile_view(request):
    profile,created=Profile.objects.get_or_create(user=request.user)

    if request.method=='POST':
        form=ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )
        if form.is_valid():
            form.save()
            return redirect('accounts:profile')
    else:
        form=ProfileForm(instance=profile)

    return render(
        request,
        'accounts/profile.html',
        {'form':form}
    )

class MyPasswordChangeView(PasswordChangeView):
    template_name='accounts/password_change.html'
    success_url='/'