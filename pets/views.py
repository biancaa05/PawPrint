from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Pet, PetImage, UserProfile
from .services import calculate_match_percentage
from django.shortcuts import redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .forms import PawPalRegisterForm, PetForm, UserProfileForm

def register_view(request):
    if request.method == 'POST':
        form = PawPalRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user, is_publisher=False)
            login(request, user)
            
            return redirect('edit_profile') 
    else:
        form = PawPalRegisterForm()
        
    return render(request, 'registration/register.html', {'form': form})
        
@login_required
def pet_feed_view(request):
    try:
        user_profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        return render(request, 'feed.html', {'matches': []})

    all_pets = Pet.objects.all()
    
    matches = []

    for pet in all_pets:
        score = calculate_match_percentage(user_profile, pet)
        
        if score > 0:
            matches.append({
                'pet': pet,
                'score': score
            })

    matches.sort(key=lambda x: x['score'], reverse=True)

    context = {
        'matches': matches,
        'user_name': request.user.first_name
    }
    
    return render(request, 'feed.html', context)

@login_required
def add_pet_view(request):
    if request.method == 'POST':
        form = PetForm(request.POST, request.FILES) 
        
        if form.is_valid():
            new_pet = form.save(commit=False)
            
            # --- AICI ESTE REZOLVAREA EROAREI ---
            # Căutăm profilul. Dacă nu există, Django îl creează pe loc, automat!
            user_profile, created = UserProfile.objects.get_or_create(user=request.user)
            
            new_pet.owner = user_profile
            new_pet.save()
            
            # Salvăm trăsăturile bifate
            form.save_m2m() 
            
            # Salvăm pozele multiple
            files = request.FILES.getlist('photos') 
            for idx, file in enumerate(files):
                is_main = True if idx == 0 else False
                PetImage.objects.create(pet=new_pet, image=file, is_main=is_main)
            
            return redirect('feed')
    else:
        form = PetForm()
        
    return render(request, 'add_pet.html', {'form': form})

@login_required
def edit_profile_view(request):
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=user_profile)
        if form.is_valid():
            form.save()
            return redirect('edit_profile')
    else:
        form = UserProfileForm(instance=user_profile)
        
    favorite_pets = [fav.pet for fav in user_profile.favorites.all().prefetch_related('pet__images')]
        
    context = {
        'form': form,
        'favorite_pets': favorite_pets,
    }
        
    return render(request, 'edit_profile.html', context)
