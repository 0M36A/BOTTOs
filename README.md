# Bottos
A versatile command and control center (CCC) for DDoS Botnet Attack Simulation & Load Generation.

**Disclaimer**
---

_The use of this software and scripts downloaded on this repository is done at your own discretion and risk and with agreement that you will be solely responsible for any damage to your or other computer system or availability disruption that results from such activities. You are solely responsible for the usage in connection with any of the software, and the author will not be liable for any damages that you may suffer or incur availability disruption on other systems in connection with using, modifying or distributing any of this software. No advice or information, whether oral or written, obtained by you from the author or from this website shall create any warranty for the software._

What is _Bottos_?
--
- Proof-of-Concept code that simulates a Client-Server botnet environment.
- Easily helps setting up a botnet chain that reports to your CCC.
- Assists in simulating DDoS attacks towards the target. (_Experimental/Research Usage Only_)
- **NEW**: Interactive CLI with guided configuration
- **NEW**: JSON configuration with presets
- **NEW**: Advanced validation and logging

Requirements
--
- Python 3

Supports
--
- Tested on Debian, Ubuntu, CentOS and MacOS High Sierra.

Features
--
- **Interactive CLI** - Step-by-step configuration with validation
- **JSON Configuration** - External configuration with presets
- **Advanced Validation** - Automatic parameter validation
- **Logging System** - Detailed logging for debugging
- **Preset Management** - Save and load configurations
- **Modern Architecture** - Object-oriented design with classes and enums

Source Code
--
- _bottos_server.py_ : This is the actual CCC Server. 
- _bottos_config.py_ : CCC loads the information about the targets to attack. 
- _bottos_client.py_ : This is the client code (bots).
- _bottos_cli.py_ : Interactive command-line interface for configuration.
- _bottos_config.json_ : External JSON configuration with presets.

How do I setup/test _Bottos_?
--
- You can test this software in a single machine itself, but the ultimate point of this software to deploy the client (bots) on different machines and the server code (CCC) on your machine.
- **very important** Make sure you modify the CCC server address on the _bottos_client.py_ code, else the bots will not connect to your CCC.

## 🚀 Quick Start

### Using the Interactive CLI
```bash
# Launch the interactive CLI
python3 bottos_cli.py

# Or use the quick launcher
python3 start_bottos.py

# See a demonstration
python3 demo_bottos.py
```

### Manual Configuration
```python
from bottos_config import set_target, set_attack_type, set_attack_code

# Configure target
set_target("192.168.1.100", 8080)

# Set attack type
set_attack_type("HTTPFLOOD")

# Set attack code
set_attack_code("LAUNCH")
```

### Using Presets
```python
from bottos_config_manager import JSONConfigManager

manager = JSONConfigManager()
manager.load_preset("http_flood")
```

## 📁 File Structure

```
bottos/
├── bottos_server.py          # CCC Server
├── bottos_client.py          # Client (bots)
├── bottos_config.py          # Configuration module
├── bottos_cli.py             # Interactive CLI
├── bottos_config.json        # JSON configuration
├── bottos_config_manager.py  # JSON manager
├── start_bottos.py           # Quick launcher
├── demo_bottos.py            # Demonstration
├── bottos_example.py         # Usage examples
├── test_bottos_final.py      # Tests
└── README.md                 # This file
```

## 🎯 Configuration Types

### Attack Types
- **HTTPFLOOD** - HTTP flooding (requires port)
- **PINGFLOOD** - ICMP flooding (no port required)

### Attack Codes
- **HALT** - Stop attacks immediately
- **LAUNCH** - Launch attack immediately
- **HOLD** - Wait for commands
- **UPDATE** - Update client

## 🧪 Testing

```bash
# Run comprehensive tests
python3 test_bottos_final.py

# Test configuration
python3 bottos_config.py

# See demonstration
python3 demo_bottos.py
```

## 📝 Logs

Logs are automatically generated in `bottos.log`:
```
2025-10-20 09:55:40,774 - bottos_config - INFO - Configuration validée: 192.168.0.105:3000
2025-10-20 09:55:40,774 - bottos_config - INFO - Configuration par défaut chargée
```

---

**Bottos v2.0 - Enhanced with Interactive CLI and Modern Architecture!**