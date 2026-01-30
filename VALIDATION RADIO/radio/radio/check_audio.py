#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'radio_archive.settings')
django.setup()

from archive.models import AudioFile

files = AudioFile.objects.all()
print(f'Total files: {files.count()}')
for f in files[:5]:
    print(f'ID: {f.id}, Title: {f.title}, File: {f.file}, URL: {f.file.url}')
