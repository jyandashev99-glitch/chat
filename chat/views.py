from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Message

# --- ASOSIY CHAT ---
@login_required
def index(request):
    if request.method == 'POST':
        text = request.POST.get('text')
        file = request.FILES.get('file') # Faylni olish
        if text or file:
            Message.objects.create(sender=request.user, text=text, file=file)
            return redirect('index')
    
    chat_messages = Message.objects.all().order_by('timestamp')
    return render(request, 'Chat/index.html', {'chat_messages': chat_messages})

# --- TAHRIRLASH (EDIT) ---
@login_required
def edit_message(request, msg_id):
    # Faqat o'ziga tegishli xabarni topish, aks holda 404 beradi
    msg = get_object_or_404(Message, id=msg_id, sender=request.user)
    
    if request.method == 'POST':
        new_text = request.POST.get('text')
        if new_text:
            msg.text = new_text
            msg.save()
            return redirect('index')
            
    return render(request, 'Chat/edit.html', {'msg': msg})

# --- O'CHIRISH (DELETE) ---
@login_required
def delete_message(request, msg_id):
    # Faqat o'ziga tegishli xabarni o'chirish
    msg = get_object_or_404(Message, id=msg_id, sender=request.user)
    msg.delete()
    return redirect('index')

# --- AUTH QISMI ---
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    return render(request, 'Auth/register.html', {'form': UserCreationForm()})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    return render(request, 'Auth/login.html', {'form': AuthenticationForm()})

def logout_view(request):
    logout(request)
    return redirect('login')