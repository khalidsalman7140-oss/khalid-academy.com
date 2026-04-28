import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-szbo9s8qz4wknq&pf%i)&-7u74@)!muup_r*yvdarwvg*h*6fa'

DEBUG = True

# تم التعديل للسماح للمتصفح بالوصول للموقع دون مشاكل
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles'
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'core.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # تم إضافة مسار مجلد القوالب العام
        'DIRS': [BASE_DIR / 'templates'], 
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'core.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# --- الإضافات القوية التي طلبتها ---

# 1. دعم اللغة العربية وتوقيت اليمن
LANGUAGE_CODE = 'ar'  # تحويل واجهة الإدارة للغة العربية
TIME_ZONE = 'Asia/Aden' # توقيت اليمن
USE_I18N = True
USE_TZ = True

# 2. إعدادات الملفات الثابتة (CSS, JS)
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

# 3. إعدادات ملفات الميديا (صور الطلاب، الشهادات، إلخ)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# 4. نوع الـ ID الافتراضي لقاعدة البيانات
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField' 