#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bottos Configuration Module v2.0
Amélioré avec validation, logging et gestion d'erreurs robuste
"""

import logging
import re
import socket
from typing import Optional, Dict, Any
from dataclasses import dataclass
from enum import Enum

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bottos.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class AttackType(Enum):
    """Types d'attaques supportés"""
    HTTPFLOOD = "HTTPFLOOD"
    PINGFLOOD = "PINGFLOOD"

class AttackCode(Enum):
    """Codes de statut d'attaque"""
    HALT = "HALT"
    LAUNCH = "LAUNCH"
    HOLD = "HOLD"
    UPDATE = "UPDATE"

@dataclass
class AttackConfig:
    """Configuration d'attaque avec validation"""
    target_host: str
    target_port: int
    attack_type: AttackType
    burst_seconds: int
    attack_code: AttackCode
    
    def __post_init__(self):
        """Validation automatique après initialisation"""
        self._validate_config()
    
    def _validate_config(self):
        """Valide la configuration d'attaque"""
        # Validation de l'IP
        if not self._is_valid_ip(self.target_host):
            raise ValueError(f"Adresse IP invalide: {self.target_host}")
        
        # Validation du port (0 autorisé pour PINGFLOOD)
        if self.attack_type == AttackType.PINGFLOOD:
            if not (0 <= self.target_port <= 65535):
                raise ValueError(f"Port invalide pour PINGFLOOD: {self.target_port}")
        else:
            if not (1 <= self.target_port <= 65535):
                raise ValueError(f"Port invalide: {self.target_port}")
        
        # Validation du délai
        if self.burst_seconds < 0:
            raise ValueError(f"Délai invalide: {self.burst_seconds}")
        
        logger.info(f"Configuration validée: {self.target_host}:{self.target_port}")
    
    def _is_valid_ip(self, ip: str) -> bool:
        """Valide une adresse IP"""
        try:
            socket.inet_aton(ip)
            return True
        except socket.error:
            return False
    
    def to_status_string(self) -> str:
        """Convertit la configuration en chaîne de statut"""
        return f"{self.target_host}_{self.target_port}_{self.attack_code.value}_{self.attack_type.value}_{self.burst_seconds}"

class BottosConfig:
    """Classe principale de configuration Bottos"""
    
    def __init__(self):
        self._config: Optional[AttackConfig] = None
        self._load_default_config()
    
    def _load_default_config(self):
        """Charge la configuration par défaut"""
        try:
            self._config = AttackConfig(
                target_host="192.168.0.105",
                target_port=3000,
                attack_type=AttackType.PINGFLOOD,
                burst_seconds=0,
                attack_code=AttackCode.HALT
            )
            logger.info("Configuration par défaut chargée")
        except Exception as e:
            logger.error(f"Erreur lors du chargement de la configuration: {e}")
            raise
    
    def update_config(self, **kwargs) -> bool:
        """Met à jour la configuration avec validation"""
        try:
            # Création d'un nouveau dictionnaire de configuration
            new_config = {
                'target_host': kwargs.get('target_host', self._config.target_host),
                'target_port': kwargs.get('target_port', self._config.target_port),
                'attack_type': kwargs.get('attack_type', self._config.attack_type),
                'burst_seconds': kwargs.get('burst_seconds', self._config.burst_seconds),
                'attack_code': kwargs.get('attack_code', self._config.attack_code)
            }
            
            # Conversion des types si nécessaire
            if isinstance(new_config['attack_type'], str):
                new_config['attack_type'] = AttackType(new_config['attack_type'])
            if isinstance(new_config['attack_code'], str):
                new_config['attack_code'] = AttackCode(new_config['attack_code'])
            
            # Création et validation de la nouvelle configuration
            self._config = AttackConfig(**new_config)
            logger.info("Configuration mise à jour avec succès")
            return True
            
        except Exception as e:
            logger.error(f"Erreur lors de la mise à jour de la configuration: {e}")
            return False
    
    def get_attack_status(self) -> str:
        """Retourne le statut d'attaque sous forme de chaîne"""
        if self._config is None:
            raise RuntimeError("Configuration non initialisée")
        return self._config.to_status_string()
    
    def get_config_dict(self) -> Dict[str, Any]:
        """Retourne la configuration sous forme de dictionnaire"""
        if self._config is None:
            return {}
        
        return {
            'target_host': self._config.target_host,
            'target_port': self._config.target_port,
            'attack_type': self._config.attack_type.value,
            'burst_seconds': self._config.burst_seconds,
            'attack_code': self._config.attack_code.value
        }
    
    def print_config(self):
        """Affiche la configuration actuelle"""
        if self._config is None:
            print("Configuration non initialisée")
            return
        
        print("=== Configuration Bottos ===")
        print(f"Host cible: {self._config.target_host}")
        print(f"Port cible: {self._config.target_port}")
        print(f"Type d'attaque: {self._config.attack_type.value}")
        print(f"Délai entre rafales: {self._config.burst_seconds}s")
        print(f"Code d'attaque: {self._config.attack_code.value}")
        print("=" * 30)

# Instance globale de configuration
config_manager = BottosConfig()

# Variables de compatibilité avec l'ancien code
ATTACK_TARGET_HOST = config_manager._config.target_host
ATTACK_TARGET_PORT = str(config_manager._config.target_port)
ATTACK_TYPE = config_manager._config.attack_type.value
ATTACK_BURST_SECONDS = str(config_manager._config.burst_seconds)
ATTACK_CODE = config_manager._config.attack_code.value
ATTACK_STATUS = config_manager.get_attack_status()

# Fonctions utilitaires
def set_target(host: str, port: int) -> bool:
    """Définit la cible d'attaque"""
    return config_manager.update_config(target_host=host, target_port=port)

def set_attack_type(attack_type: str) -> bool:
    """Définit le type d'attaque"""
    return config_manager.update_config(attack_type=attack_type)

def set_attack_code(code: str) -> bool:
    """Définit le code d'attaque"""
    return config_manager.update_config(attack_code=code)

def set_burst_delay(seconds: int) -> bool:
    """Définit le délai entre les rafales"""
    return config_manager.update_config(burst_seconds=seconds)

def reload_config():
    """Recharge la configuration"""
    global ATTACK_TARGET_HOST, ATTACK_TARGET_PORT, ATTACK_TYPE
    global ATTACK_BURST_SECONDS, ATTACK_CODE, ATTACK_STATUS
    
    config_manager._load_default_config()
    ATTACK_TARGET_HOST = config_manager._config.target_host
    ATTACK_TARGET_PORT = str(config_manager._config.target_port)
    ATTACK_TYPE = config_manager._config.attack_type.value
    ATTACK_BURST_SECONDS = str(config_manager._config.burst_seconds)
    ATTACK_CODE = config_manager._config.attack_code.value
    ATTACK_STATUS = config_manager.get_attack_status()
    
    logger.info("Configuration rechargée")

if __name__ == "__main__":
    # Test de la configuration
    print("Test de la configuration Bottos...")
    config_manager.print_config()
    print(f"Statut d'attaque: {ATTACK_STATUS}")
