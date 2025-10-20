#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Exemple d'utilisation de la configuration NetBot améliorée
"""

from netbot_config import config_manager, set_target, set_attack_type, set_attack_code, set_burst_delay

def main():
    """Démonstration des fonctionnalités de configuration"""
    
    print("=== Démonstration NetBot Configuration v2.0 ===\n")
    
    # Affichage de la configuration par défaut
    print("1. Configuration par défaut:")
    config_manager.print_config()
    print()
    
    # Test de validation avec une IP invalide
    print("2. Test de validation avec IP invalide:")
    try:
        set_target("999.999.999.999", 8080)
    except Exception as e:
        print(f"   Erreur attendue: {e}")
    print()
    
    # Test de validation avec un port invalide
    print("3. Test de validation avec port invalide:")
    try:
        set_target("192.168.1.100", 99999)
    except Exception as e:
        print(f"   Erreur attendue: {e}")
    print()
    
    # Configuration valide
    print("4. Configuration d'une cible valide:")
    if set_target("192.168.1.100", 8080):
        print("   ✓ Cible configurée avec succès")
    config_manager.print_config()
    print()
    
    # Changement de type d'attaque
    print("5. Changement du type d'attaque:")
    if set_attack_type("HTTPFLOOD"):
        print("   ✓ Type d'attaque changé vers HTTPFLOOD")
    config_manager.print_config()
    print()
    
    # Changement du code d'attaque
    print("6. Changement du code d'attaque:")
    if set_attack_code("LAUNCH"):
        print("   ✓ Code d'attaque changé vers LAUNCH")
    config_manager.print_config()
    print()
    
    # Configuration du délai
    print("7. Configuration du délai entre rafales:")
    if set_burst_delay(5):
        print("   ✓ Délai configuré à 5 secondes")
    config_manager.print_config()
    print()
    
    # Affichage du statut final
    print("8. Statut d'attaque final:")
    print(f"   {config_manager.get_attack_status()}")
    print()
    
    # Affichage de la configuration sous forme de dictionnaire
    print("9. Configuration sous forme de dictionnaire:")
    config_dict = config_manager.get_config_dict()
    for key, value in config_dict.items():
        print(f"   {key}: {value}")

if __name__ == "__main__":
    main()
