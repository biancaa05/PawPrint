<div align="center">
  
  #    PawPal
  
  **Găsește-ți prietenul perfect dintr-un singur swipe!**
  
  [![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
  [![Django](https://img.shields.io/badge/Django-6.1-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
  [![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/HTML)
  [![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/CSS)
  [![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)

</div>

<br />

## 📖 Despre Proiect

**PawPal** este o aplicație web inovatoare de tip matchmaking, concepută pentru a revoluționa procesul de adopție a animalelor de companie. Inspirată din dinamica aplicațiilor moderne de dating, platforma conectează viitorii stăpâni cu animalele de companie ideale pe baza unui algoritm personalizat de compatibilitate.

Fie că ești în căutarea unui câine energic pentru drumeții sau a unei pisici liniștite de apartament, PawPal analizează preferințele tale și îți oferă cele mai bune "Match-uri".

---

## ✨ Funcționalități Principale

*   🔥 **Smart Match Algorithm:** Calculează procentul de compatibilitate între preferințele utilizatorului și trăsăturile animalului.
*   📱 **Interfață de tip Swipe (Tinder-Style):** Carduri interactive cu funcționalitate de 💚 (Match) și ❌ (Pass).
*   📸 **Galerii Foto Dinamice:** Carusel de imagini integrat direct în cardul de profil (implementat prin CSS Scroll Snapping).
*   🎯 **Dashboard Personalizat:** Un panou de control unde utilizatorii își pot edita preferințele folosind "Bule 3D" interactive și pot vizualiza istoricul animalelor favorite.
*   🔒 **Securitate:** Autentificare sigură și protecția datelor sensibile prin variabile de mediu (`.env`).

---

## 🛠️ Arhitectură și Tehnologii

Proiectul este construit urmând cele mai bune practici de inginerie software, cu o separare clară între logică, modelele de date și interfața utilizatorului.

*   **Backend:** Python 3.12, Django 6.1
*   **Frontend:** HTML5, CSS3 (Custom Design System, Flexbox, CSS Grid), Vanilla JavaScript
*   **Bază de date:** SQLite (pentru dezvoltare locală)
*   **Version Control:** Git & GitHub

> 🚀 **Roadmap curent:** Proiectul se află în plin proces de decuplare a arhitecturii pentru a transforma backend-ul într-un **API RESTful (Django REST Framework)**, urmând ca interfața să fie complet rescrisă în **React**.

---

## 🚀 Instalare și Rulare Locală

Dacă dorești să rulezi acest proiect pe mașina ta locală, urmează pașii de mai jos:

### 1. Clonarea repozitoriului
```bash
git clone https://github.com/biancaa05/PawPal.git
cd PawPal
```

### 2. Crearea mediului virtual
```bash
python3 -m venv venv
source venv/bin/activate  # Pentru Linux/Mac
# venv\Scripts\activate    # Pentru Windows
```

### 3. Instalarea dependențelor
```bash
pip install -r requirements.txt
```

### 4. Configurarea variabilelor de mediu

Creează un fișier .env în rădăcina proiectului și adaugă cheia ta secretă:
Fragment de cod
```bash
SECRET_KEY=cheia_ta_secreta_django_aici
DEBUG=True
```
### 5. Inițializarea bazei de date
```bash
python manage.py makemigrations
python manage.py migrate
```
### 6. Pornirea serverului
```bash
python manage.py runserver
```

Aplicația va fi disponibilă la adresa http://127.0.0.1:8000/.
### 📂 Structura Proiectului
```text
PawPal/
├── manage.py
├── requirements.txt    # Dependențele proiectului
├── .env                # Variabile de mediu (ignorat de git)
├── .gitignore
├── pawpal/             # Setările principale ale proiectului
└── pets/               # Aplicația principală (Core logic)
    ├── models.py       # Modelele bazei de date (Pet, UserProfile, FavoritePet)
    ├── views.py        # Logica de business și algoritmul de match
    ├── urls.py         # Rutele aplicației
    └── resources/      # Asset-uri statice
        ├── html/       # Template-uri Django
        └── static/css/ # Fișiere CSS modulare (feed, profile, add_pet)
```

### 👩‍💻 Autor

Bianca-Florentina Turcu

    🎓 Studentă CTI @ Facultatea de Matematică și Informatică, Universitatea din București

    💻 Pasionată de Dezvoltare Software Full-Stack & Arhitecturi Backend
