#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gestionnaire de configuration JSON pour Bottos
Permet de charger et sauvegarder des configurations depuis des fichiers JSON
"""

import json
import os
import logging
from typing import Dict, Any, Optional
from bottos_config import BottosConfig, AttackType, AttackCode

logger = logging.getLogger(__name__)

class JSONConfigManager:
    """Gestionnaire de configuration JSON"""
    
    def __init__(self, config_file: str = "bottos_config.json"):
        self.config_file = config_file
        self.config_data: Optional[Dict[str, Any]] = None
        self.bottos_config = BottosConfig()
    
    def load_config_file(self) -> bool:
        """Charge le fichier de configuration JSON"""
        try:
            if not os.path.exists(self.config_file):
                logger.warning(f"Fichier de configuration {self.config_file} non trouvé")
                return False
            
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self.config_data = json.load(f)
            
            logger.info(f"Configuration chargée depuis {self.config_file}")
            return True
            
        except json.JSONDecodeError as e:
            logger.error(f"Erreur de format JSON: {e}")
            return False
        except Exception as e:
            logger.error(f"Erreur lors du chargement de la configuration: {e}")
            return False
    
    def save_config_file(self) -> bool:
        """Sauvegarde la configuration dans le fichier JSON"""
        try:
            if self.config_data is None:
                logger.error("Aucune configuration à sauvegarder")
                return False
            
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config_data, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Configuration sauvegardée dans {self.config_file}")
            return True
            
        except Exception as e:
            logger.error(f"Erreur lors de la sauvegarde: {e}")
            return False
    
    def load_preset(self, preset_name: str) -> bool:
        """Charge un preset de configuration"""
        if not self.load_config_file():
            return False
        
        if 'presets' not in self.config_data or preset_name not in self.config_data['presets']:
            logger.error(f"Preset '{preset_name}' non trouvé")
            return False
        
        preset = self.config_data['presets'][preset_name]
        
        try:
            # Conversion des types
            attack_type = AttackType(preset['attack_type'])
            attack_code = AttackCode(preset['attack_code'])
            
            # Mise à jour de la configuration
            success = self.bottos_config.update_config(
                target_host=preset['target_host'],
                target_port=preset['target_port'],
                attack_type=attack_type,
                burst_seconds=preset['burst_seconds'],
                attack_code=attack_code
            )
            
            if success:
                logger.info(f"Preset '{preset_name}' chargé avec succès")
            else:
                logger.error(f"Erreur lors du chargement du preset '{preset_name}'")
            
            return success
            
        except Exception as e:
            logger.error(f"Erreur lors du chargement du preset: {e}")
            return False
    
    def save_current_as_preset(self, preset_name: str) -> bool:
        """Sauvegarde la configuration actuelle comme preset"""
        if not self.load_config_file():
            return False
        
        # Récupération de la configuration actuelle
        current_config = self.bottos_config.get_config_dict()
        
        # Ajout du preset
        if 'presets' not in self.config_data:
            self.config_data['presets'] = {}
        
        self.config_data['presets'][preset_name] = current_config
        
        # Sauvegarde
        return self.save_config_file()
    
    def list_presets(self) -> list:
        """Liste tous les presets disponibles"""
        if not self.load_config_file():
            return []
        
        return list(self.config_data.get('presets', {}).keys())
    
    def get_server_config(self) -> Dict[str, Any]:
        """Récupère la configuration du serveur"""
        if not self.load_config_file():
            return {}
        
        return self.config_data.get('server_config', {})
    
    def get_client_config(self) -> Dict[str, Any]:
        """Récupère la configuration du client"""
        if not self.load_config_file():
            return {}
        
        return self.config_data.get('client_config', {})
    
    def update_server_config(self, **kwargs) -> bool:
        """Met à jour la configuration du serveur"""
        if not self.load_config_file():
            return False
        
        if 'server_config' not in self.config_data:
            self.config_data['server_config'] = {}
        
        self.config_data['server_config'].update(kwargs)
        return self.save_config_file()
    
    def update_client_config(self, **kwargs) -> bool:
        """Met à jour la configuration du client"""
        if not self.load_config_file():
            return False
        
        if 'client_config' not in self.config_data:
            self.config_data['client_config'] = {}
        
        self.config_data['client_config'].update(kwargs)
        return self.save_config_file()

def main():
    """Démonstration du gestionnaire de configuration JSON"""
    print("=== Gestionnaire de Configuration JSON Bottos ===\n")
    
    manager = JSONConfigManager()
    
    # Chargement de la configuration
    print("1. Chargement de la configuration JSON:")
    if manager.load_config_file():
        print("   ✓ Configuration chargée avec succès")
    else:
        print("   ✗ Erreur lors du chargement")
        return
    
    # Liste des presets
    print("\n2. Presets disponibles:")
    presets = manager.list_presets()
    for preset in presets:
        print(f"   - {preset}")
    
    # Chargement d'un preset
    if presets:
        print(f"\n3. Chargement du preset '{presets[0]}':")
        if manager.load_preset(presets[0]):
            print("   ✓ Preset chargé avec succès")
            manager.netbot_config.print_config()
        else:
            print("   ✗ Erreur lors du chargement du preset")
    
    # Configuration du serveur
    print("\n4. Configuration du serveur:")
    server_config = manager.get_server_config()
    for key, value in server_config.items():
        print(f"   {key}: {value}")
    
    # Configuration du client
    print("\n5. Configuration du client:")
    client_config = manager.get_client_config()
    for key, value in client_config.items():
        print(f"   {key}: {value}")

if __name__ == "__main__":
    main()
