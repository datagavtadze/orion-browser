# Run once:  /usr/bin/python install.py   (adds Orion to the app menu)
import shutil
from pathlib import Path

here = Path(__file__).resolve().parent
share = Path.home() / ".local/share"
target = share / "orion-app"
target.mkdir(parents=True, exist_ok=True)
for name in ("main.py", "home.html"):
    shutil.copy2(here / name, target / name)

logo = target / "orion.svg"
logo.write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">'
    '<rect width="200" height="200" rx="44" fill="#000"/>'
    '<circle cx="100" cy="100" r="44" fill="#fff"/>'
    '<ellipse cx="100" cy="100" rx="84" ry="24" fill="none" stroke="#fff" stroke-width="7" '
    'transform="rotate(-20 100 100)"/></svg>'
)

apps = share / "applications"
apps.mkdir(parents=True, exist_ok=True)
(apps / "orion.desktop").write_text(
    "[Desktop Entry]\nType=Application\nName=Orion Browser\n"
    f'Exec=/usr/bin/python "{target / "main.py"}"\nIcon={logo}\n'
    "Terminal=false\nCategories=Network;WebBrowser;\n"
)
print("Done. Open 'Orion Browser' from the app menu.")
