# runner.py
# Ce script lance script_cible.py dans un sous-processus
# et affiche uniquement l'erreur (stderr).

import subprocess
import sys
from pathlib import Path

def run_script(path_script: str):
    """
    Exécute un script Python séparément et renvoie
    (stdout, stderr, code_retour)
    """
    # On construit la commande : python script_cible.py
    cmd = [sys.executable, path_script]

    print(f"▶️ Lancement du script : {cmd}")

    process = subprocess.run(
        cmd,
        capture_output=True,   # capture stdout et stderr
        text=True              # on veut des chaînes de caractères (pas des bytes)
    )

    stdout = process.stdout
    stderr = process.stderr
    returncode = process.returncode

    return stdout, stderr, returncode


if __name__ == "__main__":
    # On suppose que script_cible.py est dans le même dossier que runner.py
    script_path = str(Path(__file__).parent / "script_cible.py")

    stdout, stderr, code = run_script(script_path)

    print("\n===== SORTIE DU SCRIPT (stdout) =====")
    print(stdout)

    print("\n===== ERREUR DU SCRIPT (stderr) =====")
    print(stderr)

    print("\nCode de retour :", code)
