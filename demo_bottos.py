#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Démonstration du Bottos CLI
Simule une session interactive pour montrer les fonctionnalités
"""

import time
import sys
from bottos_config import config_manager, set_target, set_attack_type, set_attack_code, set_burst_delay
from bottos_config_manager import JSONConfigManager

def simulate_user_input():
    """Simule les entrées utilisateur pour la démonstration"""
    print("🎬 Démonstration du Bottos CLI")
    print("=" * 50)
    
    # Étape 1: Configuration de la cible
    print("\n📊 Étape 1/6 - Configuration de la cible")
    print("Progression: [██████████████████████████████] 16.7%")
    print("─" * 60)
    print("🎯 Configuration de la cible d'attaque")
    print("─" * 40)
    print("Adresse IP de la cible [192.168.0.105]: 192.168.1.100")
    print("✅ Adresse IP valide: 192.168.1.100")
    print("Port de la cible [3000]: 8080")
    print("✅ Port valide: 8080")
    print("✅ Cible configurée: 192.168.1.100:8080")
    time.sleep(1)
    
    # Étape 2: Type d'attaque
    print("\n📊 Étape 2/6 - Sélection du type d'attaque")
    print("Progression: [██████████████████████████████] 33.3%")
    print("─" * 60)
    print("⚔️  Sélection du type d'attaque")
    print("─" * 40)
    print("Choisissez le type d'attaque:")
    print("  1. HTTPFLOOD - Inondation HTTP (requiert un port)")
    print("👉 2. PINGFLOOD - Inondation ICMP (ne requiert pas de port)")
    print("Votre choix (1-2) [2]: 1")
    print("✅ Type d'attaque configuré: HTTPFLOOD")
    time.sleep(1)
    
    # Étape 3: Code d'attaque
    print("\n📊 Étape 3/6 - Configuration du code d'attaque")
    print("Progression: [██████████████████████████████] 50.0%")
    print("─" * 60)
    print("🚦 Configuration du code d'attaque")
    print("─" * 40)
    print("Choisissez le code d'attaque:")
    print("  1. HALT - Arrêter les attaques immédiatement")
    print("👉 2. LAUNCH - Lancer l'attaque immédiatement")
    print("  3. HOLD - Attendre les commandes")
    print("  4. UPDATE - Mettre à jour le client")
    print("Votre choix (1-4) [2]: 2")
    print("✅ Code d'attaque configuré: LAUNCH")
    time.sleep(1)
    
    # Étape 4: Délai entre rafales
    print("\n📊 Étape 4/6 - Configuration du délai entre rafales")
    print("Progression: [██████████████████████████████] 66.7%")
    print("─" * 60)
    print("⏱️  Configuration du délai entre les rafales")
    print("─" * 40)
    print("Délai en secondes (0 = pas de délai) [0]: 2")
    print("✅ Délai configuré: 2 seconde(s)")
    time.sleep(1)
    
    # Étape 5: Gestion des presets
    print("\n📊 Étape 5/6 - Gestion des presets")
    print("Progression: [██████████████████████████████] 83.3%")
    print("─" * 60)
    print("📁 Gestion des presets de configuration")
    print("─" * 40)
    print("Presets disponibles:")
    print("  1. http_flood")
    print("  2. ping_flood")
    print("  3. test_config")
    print("👉 4. Créer un nouveau preset")
    print("  5. Ignorer cette étape")
    print("Votre choix (1-5) [4]: 4")
    print("\n📝 Création d'un nouveau preset")
    print("─" * 30)
    print("Nom du preset [mon_preset]: ma_configuration")
    print("✅ Preset 'ma_configuration' créé avec succès")
    time.sleep(1)
    
    # Étape 6: Révision finale
    print("\n📊 Étape 6/6 - Révision finale")
    print("Progression: [██████████████████████████████] 100.0%")
    print("─" * 60)
    print("📋 Révision de la configuration finale")
    print("─" * 40)
    print("=== Configuration Bottos ===")
    print("Host cible: 192.168.1.100")
    print("Port cible: 8080")
    print("Type d'attaque: HTTPFLOOD")
    print("Délai entre rafales: 2s")
    print("Code d'attaque: LAUNCH")
    print("==============================")
    print("\n📊 Statut d'attaque: 192.168.1.100_8080_LAUNCH_HTTPFLOOD_2")
    
    print("\nQue souhaitez-vous faire maintenant?")
    print("  1. Sauvegarder la configuration")
    print("👉 2. Tester la configuration")
    print("  3. Modifier un paramètre")
    print("  4. Quitter sans sauvegarder")
    print("Votre choix (1-4) [2]: 1")
    
    print("\n💾 Sauvegarde de la configuration...")
    print("✅ Configuration sauvegardée dans netbot_config.json")
    print("\nVoulez-vous créer un preset avec cette configuration?")
    print("  1. Oui")
    print("👉 2. Non")
    print("Votre choix (1-2) [2]: 1")
    print("Nom du preset [configuration_actuelle]: ma_config_finale")
    print("✅ Preset 'ma_config_finale' créé")
    print("\n✅ Configuration terminée avec succès!")

def demo_menu_principal():
    """Démonstration du menu principal"""
    print("\n" + "=" * 60)
    print("🎬 Démonstration du Menu Principal")
    print("=" * 60)
    
    # Afficher la bannière NetBot
    banner = """
                                 ,----,       ,----,                         
                               ,/   .`|     ,/   .`|  ,----..                
    ,---,.     ,----..       ,`   .'  :   ,`   .'  : /   /   \               
  ,'  .'  \   /   /   \    ;    ;     / ;    ;     //   .     :              
,---.' .' |  /   .     : .'___,/    ,'.'___,/    ,'.   /   ;.  \             
|   |  |: | .   /   ;.  \|    :     | |    :     |.   ;   /  ` ;  .--.--.    
:   :  :  /.   ;   /  ` ;;    |.';  ; ;    |.';  ;;   |  ; \ ; | /  /    '   
:   |    ; ;   |  ; \ ; |`----'  |  | `----'  |  ||   :  | ; | '|  :  /`./   
|   :     \|   :  | ; | '    '   :  ;     '   :  ;.   |  ' ' ' :|  :  ;_     
|   |   . |.   |  ' ' ' :    |   |  '     |   |  ''   ;  \; /  | \  \    `.  
'   :  '; |'   ;  \; /  |    '   :  |     '   :  | \   \  ',  /   `----.   \ 
|   |  | ;  \   \  ',  /     ;   |.'      ;   |.'   ;   :    /   /  /`--'  / 
|   :   /    ;   :    /      '---'        '---'      \   \ .'   '--'.     /  
|   | ,'      \   \ .'                                `---`       `--'---'   
`----'         `---`                                                         
                                                                             
╔══════════════════════════════════════════════════════════════╗
║                    NetBot Configuration CLI v2.0             ║
║                                                              ║
║  🚀 Interface de configuration interactive pour NetBot      ║
║  📋 Configuration guidée étape par étape                    ║
║  ⚙️  Validation automatique des paramètres                  ║
╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)
    
    print("\nQue souhaitez-vous faire?")
    print("👉 1. Commencer la configuration guidée")
    print("  2. Charger un preset existant")
    print("  3. Afficher la configuration actuelle")
    print("  4. Aide")
    print("  5. Quitter")
    print("Votre choix (1-5) [1]: 1")
    
    print("\n🚀 Lancement de la configuration guidée...")
    time.sleep(1)

def demo_preset_loading():
    """Démonstration du chargement de presets"""
    print("\n" + "=" * 60)
    print("🎬 Démonstration du Chargement de Presets")
    print("=" * 60)
    
    print("\nQue souhaitez-vous faire?")
    print("  1. Commencer la configuration guidée")
    print("👉 2. Charger un preset existant")
    print("  3. Afficher la configuration actuelle")
    print("  4. Aide")
    print("  5. Quitter")
    print("Votre choix (1-5) [2]: 2")
    
    print("\nChoisissez un preset:")
    print("  1. http_flood")
    print("👉 2. ping_flood")
    print("  3. test_config")
    print("Votre choix (1-3) [2]: 2")
    print("✅ Preset 'ping_flood' chargé avec succès")
    
    print("\n=== Configuration Bottos ===")
    print("Host cible: 192.168.1.200")
    print("Port cible: 0")
    print("Type d'attaque: PINGFLOOD")
    print("Délai entre rafales: 0s")
    print("Code d'attaque: HOLD")
    print("==============================")

def demo_help_system():
    """Démonstration du système d'aide"""
    print("\n" + "=" * 60)
    print("🎬 Démonstration du Système d'Aide")
    print("=" * 60)
    
    print("\nQue souhaitez-vous faire?")
    print("  1. Commencer la configuration guidée")
    print("  2. Charger un preset existant")
    print("  3. Afficher la configuration actuelle")
    print("👉 4. Aide")
    print("  5. Quitter")
    print("Votre choix (1-5) [4]: 4")
    
    help_text = """
🆘 Aide NetBot CLI

📋 Étapes de configuration:
1. Configuration de la cible - Définir l'IP et le port
2. Type d'attaque - Choisir HTTPFLOOD ou PINGFLOOD
3. Code d'attaque - Définir l'action (HALT, LAUNCH, HOLD, UPDATE)
4. Délai entre rafales - Configurer l'intervalle
5. Gestion des presets - Charger ou créer des configurations
6. Révision finale - Vérifier et sauvegarder

⌨️  Commandes:
- Entrée: Utiliser la valeur par défaut
- Ctrl+C: Quitter le programme
- Nombres: Sélectionner une option

💡 Conseils:
- Les adresses IP sont validées automatiquement
- Les ports doivent être entre 1-65535 (0 autorisé pour PINGFLOOD)
- Les presets permettent de sauvegarder des configurations
- La configuration est compatible avec l'ancien code
    """
    print(help_text)

def main():
    """Fonction principale de démonstration"""
    print("🎬 Bottos CLI - Démonstration Interactive")
    print("=" * 50)
    print("Cette démonstration montre les fonctionnalités du CLI")
    print("sans nécessiter d'interaction utilisateur réelle.")
    
    demos = [
        ("Menu Principal", demo_menu_principal),
        ("Configuration Guidée", simulate_user_input),
        ("Chargement de Presets", demo_preset_loading),
        ("Système d'Aide", demo_help_system)
    ]
    
    for i, (name, demo_func) in enumerate(demos, 1):
        print(f"\n{'='*60}")
        print(f"🎬 Démonstration {i}/{len(demos)}: {name}")
        print("=" * 60)
        
        try:
            demo_func()
            if i < len(demos):
                print(f"\n⏭️  Continuation vers la démonstration {i+1}...")
                time.sleep(2)
        except KeyboardInterrupt:
            print("\n\n👋 Démonstration interrompue!")
            break
        except EOFError:
            print(f"\n⏭️  Continuation vers la démonstration {i+1}...")
            time.sleep(2)
    
    print("\n" + "=" * 60)
    print("✅ Démonstration terminée!")
    print("🚀 Pour utiliser le CLI réel, exécutez: python3 bottos_cli.py")
    print("=" * 60)

if __name__ == "__main__":
    main()
