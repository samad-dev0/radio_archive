from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.core.files.base import ContentFile
from django.contrib.auth.models import User
from .models import Category, AudioFile
from .forms import CategoryForm, AudioFileForm, UserForm
import io
import zipfile
import mimetypes

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'login.html')

@login_required
def dashboard(request):
    if request.user.is_superuser:
        audio_count = AudioFile.objects.count()
        category_count = Category.objects.count()
        recent_activities = AudioFile.objects.order_by('-uploaded_at')[:5]
        return render(request, 'dashboard.html', {
            'audio_count': audio_count,
            'category_count': category_count,
            'recent_activities': recent_activities
        })
    else:
        return redirect('categories')

@login_required
def user_management(request):
    if not request.user.is_superuser:
        return redirect('dashboard')
    users = User.objects.all()
    return render(request, 'user_management.html', {'users': users})

@login_required
def add_user(request):
    if not request.user.is_superuser:
        return redirect('dashboard')
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('user_management')
    else:
        form = UserForm()
    return render(request, 'add_user.html', {'form': form})

@login_required
def edit_user(request, user_id):
    if not request.user.is_superuser:
        return redirect('dashboard')
    user = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('user_management')
    else:
        form = UserForm(instance=user)
    return render(request, 'edit_user.html', {'form': form})

@login_required
def delete_user(request, user_id):
    if not request.user.is_superuser:
        return redirect('dashboard')
    user = get_object_or_404(User, id=user_id)
    user.delete()
    return redirect('user_management')

@login_required
def category_management(request):
    if not request.user.is_superuser:
        return redirect('dashboard')
    categories = Category.objects.all()
    return render(request, 'category_management.html', {'categories': categories})

@login_required
def add_category(request):
    if not request.user.is_superuser:
        return redirect('dashboard')
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('category_management')
    else:
        form = CategoryForm()
    return render(request, 'add_category.html', {'form': form})

@login_required
def edit_category(request, category_id):
    if not request.user.is_superuser:
        return redirect('dashboard')
    category = get_object_or_404(Category, id=category_id)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('category_management')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'edit_category.html', {'form': form})

@login_required
def delete_category(request, category_id):
    if not request.user.is_superuser:
        return redirect('dashboard')
    category = get_object_or_404(Category, id=category_id)
    category.delete()
    return redirect('category_management')

@login_required
def categories(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {'categories': categories})

@login_required
def category_detail(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    audio_files = AudioFile.objects.filter(category=category)
    return render(request, 'category_detail.html', {'category': category, 'audio_files': audio_files})

@login_required
def audio_management(request):
    if not request.user.is_superuser:
        return redirect('dashboard')
    audio_files = AudioFile.objects.all()
    categories = Category.objects.all()
    return render(request, 'audio_management.html', {'audio_files': audio_files, 'categories': categories})

@login_required
def add_audio(request):
    if not request.user.is_superuser:
        return redirect('dashboard')
    if request.method == 'POST':
        form = AudioFileForm(request.POST, request.FILES)
        if form.is_valid():
            audio = form.save(commit=False)
            audio.uploaded_by = request.user
            uploaded = request.FILES.get('file')
            if uploaded:
                audio.file = compress_upload(uploaded)
            audio.save()
            return redirect('audio_management')
    else:
        form = AudioFileForm()
    return render(request, 'add_audio.html', {'form': form})

@login_required
def edit_audio(request, audio_id):
    if not request.user.is_superuser:
        return redirect('dashboard')
    audio = get_object_or_404(AudioFile, id=audio_id)
    if request.method == 'POST':
        form = AudioFileForm(request.POST, request.FILES, instance=audio)
        if form.is_valid():
            audio_instance = form.save(commit=False)
            # Handle edited audio file if present
            if 'file' in request.FILES:
                audio_instance.file = compress_upload(request.FILES['file'])
            audio_instance.save()
            return redirect('audio_management')
    else:
        form = AudioFileForm(instance=audio)
    return render(request, 'edit_audio.html', {
        'form': form,
        'audio': audio,
        'audio_url': audio.file.url if audio.file else None
    })

@login_required
def delete_audio(request, audio_id):
    if not request.user.is_superuser:
        return redirect('dashboard')
    audio = get_object_or_404(AudioFile, id=audio_id)
    audio.delete()
    return redirect('audio_management')

@login_required
def audio_detail(request, audio_id):
    audio = get_object_or_404(AudioFile, id=audio_id)
    return render(request, 'audio_detail.html', {'audio': audio})

@login_required
def download_audio(request, audio_id):
    audio = get_object_or_404(AudioFile, id=audio_id)
    content, filename, ctype = decompress_file(audio.file)
    response = HttpResponse(content, content_type=ctype or 'application/octet-stream')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    response['Content-Length'] = len(content)
    return response

def logout_view(request):
    logout(request)
    return redirect('login')


def compress_upload(uploaded_file):
    """
    Zip compress the uploaded file with max compression and return a ContentFile.
    The original filename is preserved inside the zip.
    """
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, mode='w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        original_name = uploaded_file.name
        zf.writestr(original_name, uploaded_file.read())
    buffer.seek(0)
    zipped_name = f"{uploaded_file.name}.zip"
    return ContentFile(buffer.getvalue(), name=zipped_name)


def decompress_file(file_field):
    """
    Decompress a zipped audio file back to its original content.
    If the stored file is not a zip, return it as-is.
    """
    file_field.open('rb')
    data = file_field.read()
    file_field.close()

    if not zipfile.is_zipfile(io.BytesIO(data)):
        guessed_type, _ = mimetypes.guess_type(file_field.name)
        return data, file_field.name, guessed_type

    with zipfile.ZipFile(io.BytesIO(data), mode='r') as zf:
        names = zf.namelist()
        if not names:
            return data, file_field.name, None
        inner_name = names[0]
        inner_bytes = zf.read(inner_name)
    guessed_type, _ = mimetypes.guess_type(inner_name)
    return inner_bytes, inner_name, guessed_type

@login_required
def delete_bulk_audio(request):
    """Supprimer plusieurs fichiers audio sélectionnés"""
    if not request.user.is_superuser:
        return redirect('dashboard')
    
    if request.method == 'POST':
        audio_ids = request.POST.getlist('audio_ids')
        deleted_count = 0
        
        for audio_id in audio_ids:
            try:
                audio = AudioFile.objects.get(id=audio_id)
                audio.delete()
                deleted_count += 1
            except AudioFile.DoesNotExist:
                continue
        
        messages.success(request, f'{deleted_count} audio(s) supprimé(s) avec succès.')
        return redirect('audio_management')
    
    return redirect('audio_management')


@login_required
def normalize_bulk_audio(request):
    """Réinitialiser plusieurs fichiers audio sélectionnés (réinitialiser les compteurs)"""
    if not request.user.is_superuser:
        return redirect('dashboard')
    
    if request.method == 'POST':
        audio_ids = request.POST.getlist('audio_ids')
        normalized_count = 0
        
        for audio_id in audio_ids:
            try:
                audio = AudioFile.objects.get(id=audio_id)
                # Réinitialiser les compteurs de lecture
                audio.play_count = 0
                audio.is_featured = False
                audio.save()
                normalized_count += 1
            except AudioFile.DoesNotExist:
                continue
        
        messages.success(request, f'{normalized_count} audio(s) réinitialisé(s) avec succès.')
        return redirect('audio_management')
    
    return redirect('audio_management')