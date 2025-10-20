#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test Final du Bottos CLI
Teste les fonctionnalités essentielles sans interaction
"""

import sys
import os
from bottos_config import config_manager, set_target, set_attack_type, set_attack_code, set_burst_delay
from bottos_config_manager import JSONConfigManager

def test_core_functionality():
    """Test des fonctionnalités essentielles"""
    print("🧪 Test des fonctionnalités essentielles...")
    
    try:
        # Test 1: Configuration de base
        print("  ✅ Configuration de la cible...")
        assert set_target("192.168.1.100", 8080) == True
        
        print("  ✅ Configuration du type d'attaque...")
        assert set_attack_type("HTTPFLOOD") == True
        
        print("  ✅ Configuration du code d'attaque...")
        assert set_attack_code("LAUNCH") == True
        
        print("  ✅ Configuration du délai...")
        assert set_burst_delay(5) == True
        
        # Test 2: Vérification de la configuration
        print("  ✅ Vérification de la configuration...")
        config_dict = config_manager.get_config_dict()
        assert config_dict['target_host'] == "192.168.1.100"
        assert config_dict['attack_type'] == "HTTPFLOOD"
        assert config_dict['attack_code'] == "LAUNCH"
        
        # Test 3: Statut d'attaque
        print("  ✅ Génération du statut d'attaque...")
        status = config_manager.get_attack_status()
        assert "192.168.1.100_8080_LAUNCH_HTTPFLOOD_5" in status
        
        return True
        
    except Exception as e:
        print(f"    ❌ Erreur: {e}")
        return False

def test_validation():
    """Test de la validation"""
    print("\n🧪 Test de la validation...")
    
    try:
        # Test IP invalide
        print("  ✅ Test IP invalide...")
        assert set_target("999.999.999.999", 8080) == False
        
        # Test port invalide
        print("  ✅ Test port invalide...")
        assert set_target("192.168.1.100", 99999) == False
        
        # Test délai négatif
        print("  ✅ Test délai négatif...")
        assert set_burst_delay(-5) == False
        
        return True
        
    except Exception as e:
        print(f"    ❌ Erreur: {e}")
        return False

def test_json_manager():
    """Test du gestionnaire JSON"""
    print("\n🧪 Test du gestionnaire JSON...")
    
    try:
        manager = JSONConfigManager()
        
        print("  ✅ Chargement du fichier JSON...")
        manager.load_config_file()
        
        print("  ✅ Liste des presets...")
        presets = manager.list_presets()
        print(f"    📁 {len(presets)} presets disponibles")
        
        print("  ✅ Configuration serveur...")
        server_config = manager.get_server_config()
        assert isinstance(server_config, dict)
        
        print("  ✅ Configuration client...")
        client_config = manager.get_client_config()
        assert isinstance(client_config, dict)
        
        return True
        
    except Exception as e:
        print(f"    ❌ Erreur: {e}")
        return False

def test_cli_components():
    """Test des composants du CLI"""
    print("\n🧪 Test des composants du CLI...")
    
    try:
        print("  ✅ Import BottosCLI...")
        from bottos_cli import BottosCLI
        
        print("  ✅ Création de l'instance...")
        cli = BottosCLI()
        
        print("  ✅ Vérification des attributs...")
        assert hasattr(cli, 'json_manager')
        assert hasattr(cli, 'running')
        assert hasattr(cli, 'current_step')
        assert hasattr(cli, 'total_steps')
        
        print("  ✅ Test des méthodes de base...")
        cli.clear_screen()
        cli.print_banner()
        
        return True
        
    except Exception as e:
        print(f"    ❌ Erreur: {e}")
        return False

def test_demo_script():
    """Test du script de démonstration"""
    print("\n🧪 Test du script de démonstration...")
    
    try:
        print("  ✅ Import demo_bottos...")
        from demo_bottos import main as demo_main
        
        print("  ✅ Exécution de la démonstration...")
        demo_main()
        
        return True
        
    except Exception as e:
        print(f"    ❌ Erreur: {e}")
        return False

def main():
    """Fonction principale de test"""
    print("🎯 Test Final du Bottos CLI")
    print("=" * 50)
    
    tests = [
        ("Fonctionnalités essentielles", test_core_functionality),
        ("Validation", test_validation),
        ("Gestionnaire JSON", test_json_manager),
        ("Composants CLI", test_cli_components),
        ("Script de démonstration", test_demo_script)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                print(f"✅ {test_name}: RÉUSSI")
                passed += 1
            else:
                print(f"❌ {test_name}: ÉCHEC")
        except Exception as e:
            print(f"❌ {test_name}: ERREUR - {e}")
    
    print(f"\n{'='*50}")
    print(f"📊 Résultats: {passed}/{total} tests réussis")
    print("=" * 50)
    
    if passed == total:
        print("🎉 Tous les tests sont passés!")
        print("🚀 Le Bottos CLI est prêt à être utilisé!")
        print("\n💡 Pour lancer le CLI:")
        print("   python3 bottos_cli.py")
        print("   python3 start_bottos.py")
        print("   python3 demo_bottos.py")
        return True
    else:
        print(f"⚠️  {total - passed} test(s) ont échoué")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
