# 🍵 ChaiAurDjango - Django Learning Project

A comprehensive Django web application for managing and exploring different varieties of chai (tea). This project demonstrates various Django concepts including models, views, forms, admin interface, and modern frontend styling with Tailwind CSS.

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Learning Objectives](#-learning-objectives)
- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Setup Instructions](#-setup-instructions)
- [Database Models](#-database-models)
- [Key Django Concepts Learned](#-key-django-concepts-learned)
- [Usage](#-usage)
- [API Endpoints](#-api-endpoints)
- [Troubleshooting](#-troubleshooting)
- [Future Enhancements](#-future-enhancements)

## 🎯 Project Overview

ChaiAurDjango is a learning-focused Django project that manages a chai (tea) catalog system. It includes functionality for displaying chai varieties, managing stores, handling user reviews, and issuing certificates. The project integrates modern frontend technologies like Tailwind CSS for responsive design.

## 📚 Learning Objectives

Through this project, I learned and implemented:

### Core Django Concepts
- **Models & Database Design**: Created complex relationships (One-to-One, One-to-Many, Many-to-Many)
- **Views & Templates**: Function-based views with dynamic content rendering
- **Forms & User Input**: Django forms with ModelChoiceField and validation
- **URL Routing**: URL patterns and parameter passing
- **Admin Interface**: Customized admin panels with inline editing
- **Static Files Management**: CSS, images, and media file handling

### Advanced Features
- **Image Upload**: ImageField with Pillow integration
- **Database Migrations**: Schema changes and data migration
- **Template Inheritance**: Base templates and block system
- **Django Forms**: Form handling and CSRF protection
- **Media Files**: File upload and serving

### Frontend Integration
- **Tailwind CSS**: Modern utility-first CSS framework
- **DaisyUI**: Component library for enhanced UI
- **Responsive Design**: Mobile-first approach
- **Hot Reload**: Browser auto-refresh during development

## ✨ Features

### 🍵 Chai Management
- Display all chai varieties with images and descriptions
- Individual chai detail pages
- Categorization by tea types (Black, Green, Herbal, etc.)
- Image upload for each chai variety

### 🏪 Store Management
- Store locations and chai variety associations
- Many-to-many relationships between stores and chai varieties
- Dynamic store filtering based on selected chai variety

### 📝 Review System
- User reviews and ratings for chai varieties
- One-to-many relationship linking users to chai reviews
- Date tracking for reviews

### 🏆 Certificate System
- One-to-one relationship for chai certificates
- Certificate issuing and validation dates
- Unique certificate numbers

### 🎨 Modern UI/UX
- Responsive design with Tailwind CSS
- Clean and intuitive interface
- Form-based interactions
- Professional styling with hover effects

## 🛠 Technology Stack

### Backend
- **Django 5.2.6** - Python web framework
- **Python 3.10** - Programming language
- **SQLite** - Database (development)
- **Pillow** - Image processing library

### Frontend
- **Tailwind CSS** - Utility-first CSS framework
- **DaisyUI** - Component library
- **HTML5** - Markup language
- **CSS3** - Styling

### Development Tools
- **django-browser-reload** - Auto-refresh during development
- **django-tailwind** - Tailwind CSS integration
- **Virtual Environment** - Python dependency isolation

## 📁 Project Structure

```
django with chaio=/
├── chaiaurdjango/                    # Main Django project
│   ├── manage.py                     # Django management script
│   ├── db.sqlite3                    # SQLite database
│   ├── chaiaurdjango/                # Project configuration
│   │   ├── __init__.py
│   │   ├── settings.py               # Project settings
│   │   ├── urls.py                   # Main URL configuration
│   │   ├── views.py                  # Project-level views
│   │   ├── wsgi.py                   # WSGI configuration
│   │   └── asgi.py                   # ASGI configuration
│   ├── chai/                         # Chai app
│   │   ├── __init__.py
│   │   ├── admin.py                  # Admin configurations
│   │   ├── apps.py                   # App configuration
│   │   ├── models.py                 # Database models
│   │   ├── views.py                  # View functions
│   │   ├── urls.py                   # App URL patterns
│   │   ├── forms.py                  # Django forms
│   │   ├── migrations/               # Database migrations
│   │   └── templates/                # HTML templates
│   │       └── chai/
│   │           ├── all_chai.html     # Chai listing page
│   │           ├── chai_detail.html  # Individual chai page
│   │           └── chai_stores.html  # Store finder page
│   ├── theme/                        # Tailwind theme app
│   │   ├── apps.py
│   │   ├── static_src/               # Tailwind source files
│   │   └── templates/
│   │       └── base.html             # Base template
│   ├── templates/                    # Global templates
│   │   ├── layout.html               # Main layout template
│   │   └── website/
│   │       └── index.html            # Homepage
│   └── static/                       # Static files
│       └── style.css                 # Custom CSS
├── .venv/                            # Virtual environment
├── start-dev-servers.ps1             # Development server script
├── start-tailwind.ps1                # Tailwind watcher script
└── README.md                         # This file
```

## ⚙️ Setup Instructions

### Prerequisites
- Python 3.10+
- Node.js (for Tailwind CSS)
- Git

### 1. Clone the Repository
```bash
git clone <repository-url>
cd "django with chaio="
```

### 2. Set Up Virtual Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment (Windows)
.venv\Scripts\activate

# Activate virtual environment (Linux/Mac)
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
# Navigate to Django project
cd chaiaurdjango

# Install Python packages
pip install django
pip install Pillow
pip install django-browser-reload
pip install django-tailwind

# Install Tailwind CSS
python manage.py tailwind install
```

### 4. Database Setup
```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser
```

### 5. Start Development Servers

#### Option A: Using PowerShell Scripts
```powershell
# Start Django server (Terminal 1)
.\start-dev-servers.ps1

# Start Tailwind watcher (Terminal 2)
.\start-tailwind.ps1
```

#### Option B: Manual Start
```bash
# Terminal 1: Django development server
python manage.py runserver

# Terminal 2: Tailwind CSS watcher
python manage.py tailwind start
```

### 6. Access the Application
- **Main Application**: http://127.0.0.1:8000/
- **Admin Interface**: http://127.0.0.1:8000/admin/
- **Chai Varieties**: http://127.0.0.1:8000/chai/
- **Store Finder**: http://127.0.0.1:8000/chai/chai_stores/

## 💾 Database Models

### ChaiVarity Model
```python
class chaiVarity(models.Model):
    CHAI_TYPE_CHOICE = [
        ('black', 'Black Tea'),
        ('green', 'Green Tea'),
        ('herbal', 'Herbal Tea'),
        ('oolong', 'Oolong Tea'),
        ('white', 'White Tea'),
        ('chamomile', 'Chamomile Tea'),
        ('peppermint', 'Peppermint Tea'),
    ]
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='chais/')
    date_added = models.DateTimeField(default=timezone.now)
    type = models.CharField(max_length=20, choices=CHAI_TYPE_CHOICE)
    description = models.TextField(default='')
```

### Relationships Implemented

#### One-to-Many: Chai → Reviews
```python
class Review(models.Model):
    chai = models.ForeignKey(chaiVarity, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField()
    date_added = models.DateTimeField(default=timezone.now)
```

#### Many-to-Many: Store ↔ Chai
```python
class Store(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    chai_varieties = models.ManyToManyField(chaiVarity, related_name='stores')
```

#### One-to-One: Chai → Certificate
```python
class ChaiCertificate(models.Model):
    chai = models.OneToOneField(chaiVarity, on_delete=models.CASCADE, related_name='certificate')
    issued_by = models.CharField(max_length=100)
    issue_date = models.DateTimeField(default=timezone.now)
    certificate_number = models.CharField(max_length=100, unique=True, default='CERT-000')
    valid_until = models.DateTimeField()
```

## 🧠 Key Django Concepts Learned

### 1. Models & Database Design
- **Field Types**: CharField, TextField, ImageField, DateTimeField, IntegerField
- **Relationships**: ForeignKey, ManyToManyField, OneToOneField
- **Model Methods**: `__str__()` for string representation
- **Choices**: Using tuples for dropdown selections
- **Default Values**: Setting default values for fields

### 2. Views & URL Routing
- **Function-Based Views**: Simple view functions
- **URL Parameters**: Capturing dynamic URL segments
- **Template Rendering**: Passing context data to templates
- **HTTP Methods**: Handling GET and POST requests
- **Error Handling**: Using `get_object_or_404`

### 3. Forms & User Input
- **Django Forms**: Creating forms from models
- **Form Validation**: `is_valid()` and `cleaned_data`
- **CSRF Protection**: Cross-site request forgery prevention
- **ModelChoiceField**: Dropdown with model instances
- **Form Rendering**: `{{ form.as_p }}` template rendering

### 4. Templates & Frontend
- **Template Inheritance**: `{% extends %}` and `{% block %}`
- **Template Tags**: `{% for %}`, `{% if %}`, `{% csrf_token %}`
- **Static Files**: `{% load static %}` and `{% static %}`
- **URL Naming**: `{% url 'name' %}` for reverse URL lookup

### 5. Admin Interface
- **Model Registration**: `admin.site.register()`
- **Custom Admin**: `ModelAdmin` classes
- **Inline Editing**: `TabularInline` for related models
- **List Display**: Customizing admin list views
- **Search & Filtering**: Adding search and filter capabilities

### 6. Static Files & Media
- **Static Files**: CSS, JavaScript, images
- **Media Files**: User-uploaded content
- **File Upload**: ImageField with upload_to parameter
- **File Serving**: Development vs production file serving

## 🚀 Usage

### Adding Chai Varieties
1. Access admin at `/admin/`
2. Log in with superuser credentials
3. Add new chai varieties with images and descriptions

### Viewing Chai Collection
1. Visit `/chai/` to see all chai varieties
2. Click on individual chai for detailed view
3. Use the responsive card layout to browse

### Finding Stores
1. Go to `/chai/chai_stores/`
2. Select a chai variety from dropdown
3. Submit form to see stores selling that variety

### Managing Reviews
1. Add reviews through the admin interface
2. Associate reviews with specific chai varieties
3. Include ratings and comments

## 🔗 API Endpoints

| URL Pattern | View Function | Description |
|-------------|---------------|-------------|
| `/` | `home` | Homepage |
| `/about/` | `about` | About page |
| `/contact/` | `contact` | Contact page |
| `/services/` | `services` | Services page |
| `/admin/` | Django Admin | Admin interface |
| `/chai/` | `all_chai` | All chai varieties |
| `/chai/<id>/` | `chai_detail` | Individual chai detail |
| `/chai/chai_stores/` | `chai_store_view` | Store finder |

## 🐛 Troubleshooting

### Common Issues & Solutions

#### 1. Module Import Errors
```bash
# Issue: django_browser_reload not found
# Solution:
pip install django-browser-reload
```

#### 2. Image Upload Issues
```bash
# Issue: Cannot use ImageField because Pillow is not installed
# Solution:
pip install Pillow
```

#### 3. Template Errors
```python
# Issue: 'block' tag with name 'content' appears more than once
# Solution: Ensure only one {% block content %} per template
```

#### 4. Static Files Not Loading
```python
# In settings.py, ensure:
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
    os.path.join(BASE_DIR, 'theme', 'static'),
]
```

#### 5. Database Migration Issues
```bash
# Reset migrations if needed:
python manage.py migrate --fake chai zero
python manage.py makemigrations chai
python manage.py migrate
```

### Development Server Issues
```bash
# If server won't start:
1. Check virtual environment is activated
2. Ensure you're in the correct directory (chaiaurdjango/)
3. Verify all dependencies are installed
4. Check for syntax errors in Python files
```

## 🔮 Future Enhancements

### Planned Features
- [ ] User authentication and registration
- [ ] User profiles and preferences
- [ ] Advanced search and filtering
- [ ] Shopping cart functionality
- [ ] Payment integration
- [ ] Email notifications
- [ ] REST API with Django REST Framework
- [ ] Testing suite with pytest
- [ ] Deployment configuration
- [ ] Docker containerization

### Technical Improvements
- [ ] Class-based views migration
- [ ] Custom user model
- [ ] Advanced form handling
- [ ] Caching implementation
- [ ] Performance optimization
- [ ] Security enhancements
- [ ] Internationalization (i18n)
- [ ] Accessibility improvements

## 📖 Learning Resources

### Django Documentation
- [Django Official Docs](https://docs.djangoproject.com/)
- [Django Models](https://docs.djangoproject.com/en/5.2/topics/db/models/)
- [Django Views](https://docs.djangoproject.com/en/5.2/topics/http/views/)
- [Django Forms](https://docs.djangoproject.com/en/5.2/topics/forms/)

### Additional Resources
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [DaisyUI Components](https://daisyui.com/components/)
- [Django Best Practices](https://django-best-practices.readthedocs.io/)

## 🤝 Contributing

This is a learning project, but suggestions and improvements are welcome! Feel free to:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📝 License

This project is created for educational purposes. Feel free to use it as a reference for your own Django learning journey.

---

**Happy Learning! 🍵✨**

*This project demonstrates the power of Django for rapid web development and the integration of modern frontend technologies for creating beautiful, functional web applications.*