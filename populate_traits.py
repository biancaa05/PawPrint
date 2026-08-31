import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pawpal.settings')
django.setup()

from pets.models import Trait

def populare_baza_de_date():
    trasaturi = [
        # 1. ENERGIE & TEMPERAMENT (Cum se comportă?)
        "Activ ⚡", "Couch Potato 🧘", "Jucăuș 🎾", "Liniștit 🤫", "Afectuos ❤️", 
        "Independent 🐾", "Prietenos 🥰", "Curios 🕵️", "Protector 🛡️", 
        "Inteligent 🧠", "Amuzant 🤪", "Curajos 🦁", "Vocal 🗣️", "Timid 🫣",
        "Mândru 👑", "Răbdător ⏳", "Explorator 🗺️", 
        "Misterios 🕶️", "Ascultător 👂",
        "Vigilent 👀", "Sensibil 🥺",
        
        # 2. STIL DE VIAȚĂ (Cui i se potrivește?)
        "Aventurier 🏕️", "Sportiv 🏃", "Sedentar 🛋️", "Călător ✈️", 
        "Spontan 🎲", "Familist 🏡", "Muncitor 💼", "Flexibil 🌍",
        "Casnic 🍵", "Dinamic 🌪️", "Rutinat 📅", "Relaxat 🌴",
        "Matinal 🌅", "Nocturn 🦉", "Outdoor 🌳", "Indoor 🏠",
        
        # 3. COMPATIBILITATE & SOCIALIZARE (Cu cine se înțelege?)
        "Iubește Copiii 👶", "Iubește-Câinii 🐕", "Iubește-Pisicile 🐈",
        "Sociabil 🎉", "Singuratic 👑", "Lider 🐺",
        "Tolerant 🤝", "Atașat 🔗", "Primitor 🚪", "Rezervat 🧊",
        
        # 4. CERINȚE DE MEDIU (Unde trăiește cel mai bine?)
        "De Apartament 🏢", "De curte 🏡", "Evadator 🏃", "De Fermă 🚜",
        "Urban 🏙️", "Rural 🌻", "Mediu Spațios 🏰", "Mediu Călduros 🌡️", 
        "Mediu Răcoros ❄️", "Mediu Securizat 🧱",
        
        # 5. ASPECT & ÎNGRIJIRE (Cât timp necesită mentenanța?)
        "Hipoalergenic 🌿", "Curat ✨", "Mâncăcios 🍔", 
        "Înotător 🏊", "Low-Maintenance 🧼", "Pufos ☁️",
        "Minuscul 🐭", "Masiv 🐘",
        "Gurmand 🍩", "Mofturos 🥩", "Fotogenic 📸", "Elegant 🎩",
        
        # 6. STATUS MEDICAL & DRESAJ (Background verificabil)
        "Sănătos 💪", "Sterilizat ✂️", "Vaccinat 💉", "Deparazitat 🐛", 
        "Microcipat 📟", "Dresat 🚽", "Agil 🏆",
        "Terapie 🫂", "Pază 🚨"
    ]

    print("Curăț baza de date veche...")
    Trait.objects.all().delete()
    
    print("Încep popularea cu peste 80 de trăsături scurte (Vocabular Avansat)...")
    counter = 0
    for nume in trasaturi:
        trait, created = Trait.objects.get_or_create(name=nume)
        if created:
            counter += 1
            
    print(f"\n✅ Gata! Au fost adăugate {counter} trăsături NOI în baza de date.")

if __name__ == '__main__':
    populare_baza_de_date()