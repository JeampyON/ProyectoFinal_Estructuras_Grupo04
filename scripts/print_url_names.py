import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
import django
django.setup()
from django.urls import get_resolver
names = sorted([k for k in get_resolver().reverse_dict.keys() if isinstance(k, str)])
for n in names:
    print(n)
