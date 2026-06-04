INSTALLED_APPS = [
    # Default Django apps...
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    

    # Our apps
    'appointments',
    'chat',
    'video',


    'core',
    'rest_framework',
    'channels',
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'healhub',
        'USER': 'postgres',
        'PASSWORD': 'harsha11',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

ASGI_APPLICATION = 'healhub_backend.asgi.application'

# Add Channels layer (for later)
CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels.layers.InMemoryChannelLayer"
    },
}

