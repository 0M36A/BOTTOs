#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de lancement rapide pour Bottos CLI
"""

import sys
import os

# Ajouter le répertoire courant au path Python
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from bottos_cli import main
    main()
except ImportError as e:
    print(f"❌ Erreur d'importation: {e}")
    print("Assurez-vous que tous les fichiers sont présents dans le répertoire.")
    sys.exit(1)
except Exception as e:
    print(f"❌ Erreur inattendue: {e}")
    sys.exit(1)
