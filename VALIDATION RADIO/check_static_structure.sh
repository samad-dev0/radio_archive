#!/bin/bash
# Script de vérification de la structure statique

echo "🔍 Vérification de la structure des fichiers statiques..."
echo ""

# Vérifier le dossier static
if [ -d "radio/static" ]; then
    echo "✓ Dossier static/ trouvé"
else
    echo "✗ Dossier static/ MANQUANT"
fi

# Vérifier les dossiers CSS et JS
if [ -d "radio/static/css" ]; then
    echo "✓ Dossier static/css/ trouvé"
    echo "  Fichiers CSS:"
    ls -1 radio/static/css/ | sed 's/^/    - /'
else
    echo "✗ Dossier static/css/ MANQUANT"
fi

echo ""

if [ -d "radio/static/js" ]; then
    echo "✓ Dossier static/js/ trouvé"
    echo "  Fichiers JS:"
    ls -1 radio/static/js/ | sed 's/^/    - /'
else
    echo "✗ Dossier static/js/ MANQUANT"
fi

echo ""
echo "📝 Vérification des templates:"

# Vérifier si login.html a été migré
if grep -q "{% load static %}" radio/templates/login.html; then
    echo "✓ login.html utilise {% load static %}"
else
    echo "✗ login.html NE utilise PAS {% load static %}"
fi

if grep -q "{% static 'css/login.css' %}" radio/templates/login.html; then
    echo "✓ login.html inclut les CSS statiques"
else
    echo "✗ login.html N'inclut PAS les CSS statiques"
fi

if grep -q "{% static 'js/login.js' %}" radio/templates/login.html; then
    echo "✓ login.html inclut les JS statiques"
else
    echo "✗ login.html N'inclut PAS les JS statiques"
fi

echo ""
echo "⚙️ Vérification de settings.py:"

if grep -q "STATIC_URL = '/static/'" radio/radio_archive/settings.py; then
    echo "✓ STATIC_URL configuré"
else
    echo "✗ STATIC_URL NON configuré"
fi

if grep -q "STATICFILES_DIRS" radio/radio_archive/settings.py; then
    echo "✓ STATICFILES_DIRS configuré"
else
    echo "✗ STATICFILES_DIRS NON configuré"
fi

echo ""
echo "📊 Statistiques:"
echo "  - Fichiers CSS: $(ls -1 radio/static/css/ 2>/dev/null | wc -l)"
echo "  - Fichiers JS: $(ls -1 radio/static/js/ 2>/dev/null | wc -l)"
echo ""
echo "✅ Vérification terminée!"
