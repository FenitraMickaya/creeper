# Creeper — mini serveur TCP de popups (prototype)

Prototype Python très court : un serveur TCP écoute sur le port **9999** et
affiche une fenêtre popup quand un client envoie le message
`catch me if you can`.

## État

Prototype **incomplet** (Windows uniquement) :

- `test.py` utilise `win32gui`, `win32api` et `win32con` (paquet `pywin32`)
  sans les importer — il faut ajouter `import win32gui, win32api, win32con`
  pour l'exécuter sous Windows ;
- la branche de relais (`self.server.sendall`) n'est pas fonctionnelle en
  l'état (`socketserver` ne fournit pas `sendall` sur le serveur) ;
- aucune gestion de fermeture du serveur (le thread `serve_forever` tourne
  indéfiniment).

## Lancer

```bash
python test.py
```

Le serveur écoute alors sur `0.0.0.0:9999`. Côté client, envoyer la chaîne
attendue par TCP :

```bash
python -c "import socket; s=socket.create_connection(('127.0.0.1',9999)); s.sendall(b'catch me if you can'); s.close()"
```

## Fichiers

```
creeper/
├── test.py     # serveur TCP + popup win32
└── README.md
```
