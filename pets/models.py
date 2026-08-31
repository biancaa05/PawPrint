from django.db import models
from django.contrib.auth.models import User

class Trait(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_publisher = models.BooleanField(default=False)
    preferences = models.ManyToManyField(Trait, blank=True)
    profile_picture = models.ImageField(upload_to='pet_images/', blank=True, null=True)

    def __str__(self):
        return self.user.username


class Pet(models.Model):
    # Main pet types
    PET_TYPES = [
        ('caine', 'Câine'),
        ('pisica', 'Pisică'),
        ('pasare', 'Pasăre'),
        ('hamster', 'Hamster'),
        ('porc_de_guineea', 'Porc de Guineea'),
        ('iepure', 'Iepure'),
        ('reptila', 'Reptilă'),
        ('peste', 'Pește'),
        ('broasca', 'Broască'),
        ('altele', 'Altele'),
    ]

    # BREED_CHOICES_DICT maps species group labels to a list of (code, label) pairs.
    BREED_CHOICES_DICT = {
        'Câine': [
            ('akita', 'Akita Inu'), ('amstaff', 'Amstaff'), ('beagle', 'Beagle'),
            ('bichon_frise', 'Bichon Frise'), ('bichon_maltez', 'Bichon Maltez'),
            ('bichon_havanese', 'Bichon Havanese'), ('bichon_bolonese', 'Bichon Bolognese'),
            ('border_collie', 'Border Collie'), ('boston_terrier', 'Boston Terrier'),
            ('boxer', 'Boxer'), ('bulldog_englez', 'Bulldog Englez'),
            ('bulldog_francez', 'Bulldog Francez'), ('caniche', 'Caniche'),
            ('chihuahua', 'Chihuahua'), ('chow_chow', 'Chow Chow'),
            ('ciobanesc_caucazian', 'Ciobănesc Caucazian'), ('ciobanesc_german', 'Ciobănesc German'),
            ('ciobanesc_mioritic', 'Ciobănesc Mioritic'), ('cocker_spaniel', 'Cocker Spaniel'),
            ('doberman', 'Doberman'), ('golden_retriever', 'Golden Retriever'),
            ('husky_siberian', 'Husky Siberian'), ('jack_russell', 'Jack Russell Terrier'),
            ('labrador', 'Labrador Retriever'), ('pomeranian', 'Pomeranian'),
            ('pug', 'Pug (Mops)'), ('rottweiler', 'Rottweiler'), ('samoyed', 'Samoyed'),
            ('shih_tzu', 'Shih Tzu'), ('teckel', 'Teckel (Dachshund)'),
            ('yorkshire', 'Yorkshire Terrier'), ('caine_metis', 'Metis (Maidanez)'),
            ('altele', 'Altele')
        ],
        'Pisică': [
            ('albastra_de_rusia', 'Albastră de Rusia'), ('australian_mist', 'Australian Mist'),
            ('bengaleza', 'Bengaleză'), ('bombay', 'Bombay'),
            ('british_shorthair', 'British Shorthair'), ('burmilla', 'Burmilla'),
            ('european', 'Europeană (Comună)'),
            ('maine_coon', 'Maine Coon'), ('norvegiana_de_padure', 'Norvegiană de Pădure'),
            ('persana', 'Persană'), ('ragdoll', 'Ragdoll'),
            ('scottish_fold', 'Scottish Fold'), ('sfinx', 'Sfinx (Fără păr)'),
            ('siameza', 'Siameză'), ('pisica_metis', 'Metis (Maidaneză)'),
            ('altele', 'Altele/ Nu știu')
        ],
        'Pasăre': [
            ('canar', 'Canar'), ('nimfa', 'Papagal Nimfă'),
            ('perus', 'Papagal Peruș'), ('jako', 'Papagal Jako'),
            ('papagal_betta', 'Papagal Betta'), ('porumbel', 'Porumbel'),
            ('altele', 'Altele/ Nu știu')
        ],
        'Hamster': [
            ('hamster_sirian', 'Hamster Sirian'), ('hamster_pitic', 'Hamster Pitic'),
            ('hamster_chinez', 'Hamster Chinez'), ('altele', 'Altele/ Nu știu')
        ],
        'Porc de guineea': [
            ('abisinian', 'Abisinian'), ('american_crested', 'American Crested'),
            ('english_crested', 'English Crested'), ('rex', 'Rex'), ('peruvian', 'Peruvian'),
            ('altele', 'Altele/ Nu știu')
        ],
        'Iepure': [
            ('albastru_vienez', 'Albastru Vienez'), ('argintiu_francez', 'Argintiu Francez'),
            ('arlechin', 'Arlechin'), ('californian', 'Californian'), ('chinchilla', 'Chinchilla'),
            ('neozeelandez_alb', 'Neozeelandez Alb'), ('neozeelandez_rosu', 'Neozeelandez Roșu'),
            ('olandez', 'Olandez'), ('uriasul_belgian', 'Uriașul Belgian'),
            ('uriasul_german_alb', 'Uriașul German Alb'), ('uriasul_german_pestrit', 'Uriașul German Pestrit'),
            ('altele', 'Altele/ Nu știu')
        ],
        'Reptilă': [
            ('broasca_testoasa', 'Broască Țestoasă'), ('iguana', 'Iguana'),
            ('sarpe', 'Șarpe'), ('gecko', 'Gecko'), ('altele', 'Altele/ Nu știu')
        ],
        'Pește': [
            ('guppy', 'Guppy'), ('betta', 'Betta'), ('corydoras', 'Corydoras'),
            ('gourami', 'Gourami'), ('molly', 'Molly'), ('neon', 'Neon'),
            ('platy', 'Platy'), ('scalar', 'Scalar'), ('xipho', 'Xipho'),
            ('zebra_danio', 'Zebra Danio'), ('altele', 'Altele/ Nu știu')
        ],
        'Broască': [
            ('broasca_tropicala', 'Broască Tropicală'), ('broasca_terestra', 'Broască Terestră'),
            ('broasca_de_apa', 'Broască de Apă'), ('altele', 'Altele/ Nu știu')
        ],
        'Altele': [
            ('altele', 'Altele/ Nu știu')
        ]
    }

    BREED_CHOICES = [(group_label, tuple(breeds)) for group_label, breeds in BREED_CHOICES_DICT.items()]

    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    
    species = models.CharField(max_length=20, choices=PET_TYPES)
    breed = models.CharField(max_length=100, choices=BREED_CHOICES)
    
    age_years = models.IntegerField(default=0, help_text="Varsta în ani")
    age_months = models.IntegerField(default=0, help_text="Varsta rămasă în luni (0-11)")
    
    traits = models.ManyToManyField(Trait, blank=True)
    
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_species_display()} - {self.breed} (a lui {self.owner.user.first_name})"


class PetImage(models.Model):
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='images')
    
    image = models.ImageField(upload_to='pet_pictures/')
    
    is_main = models.BooleanField(default=False) 

    def __str__(self):
        return f"Poză pentru {self.pet.get_species_display()}"

class FavoritePet(models.Model):
    user_profile = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='favorites')
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user_profile', 'pet')

    def __str__(self):
        return f"{self.user_profile.user.first_name} a dat like la {self.pet.get_species_display()}"