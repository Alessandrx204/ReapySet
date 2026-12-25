
<p align="center">
  <img src="src/ReapySet/resources/icon.png"
       width="160"
       alt="ReapySet logo">
</p>

<h1 align="center">(W.I.P.)ReapySet</h1>



<h3 align="center">developer environment initialiser written in pyside6</h3>
<h4 align="center">(still eavily in development)</h3>



<p align="center">
  <img src="https://img.shields.io/badge/macOS-Apple%20Silicon%20%7C%20Intel-626262?labelColor=414141&logo=apple&logoColor=white&style=flat" alt="macOS">
  <img src="https://img.shields.io/badge/Linux-414141?logo=linux&logoColor=white&style=flat" alt="Linux">
  <img src="https://img.shields.io/badge/Windows-414141?logo=windows&logoColor=white&style=flat" alt="Windows">
  <br>
  <img src="https://img.shields.io/badge/Python%20source-Cross--platform-7955B5?labelColor=414141&logo=python&logoColor=white&style=flat" alt="Cross-platform Python source">
</p>

# ReapySet 🚀

**A modern, lightweight and opinionated project bootstrapper for developers.**

ReapySet is a desktop application designed to quickly scaffold development workspaces for multiple programming languages with minimal setup friction.

> ⚠️ **Work in Progress (WIP)**
> 
> ReapySet is currently under active development. Features may be incomplete, unstable, or subject to breaking changes.

---

## ✨ Vision

The goal of ReapySet is to provide a clean and fast way to:

- Create development workspaces
- Configure interpreters automatically
- Initialise environments
- Select package managers
- Generate language-specific project structures
- Open projects directly in your preferred editor
- Apply boilerplates/templates

Think of it as a **developer launcher + project initialiser**, with a focus on clarity and usability.

---

## Current Features

### Project Setup
- Default Location: Projects are created by default in user/projects/....
-	Dynamic Directory Creation: Any missing nested directories will be created on the fly. Please note that creating deeply nested structures may slightly increase initial setup time.

 **Editor Integration**
- (currently PyCharm, VSCode, Zed, CLion, IntelliJ IDEA, Notepad++, Godot's editor, nVim & Sublime text are enabled by default but any editor  can be removed or added  or edited the startup command, via config file, just  make sure to follow there given instruction)
(a No editor option is available as well)
- Cookiecutter's boilerplates support *(in works)*

- Customisation: You can easily add, remove, or modify the startup commands for any editor via the configuration file. Please ensure you follow the specific instructions provided within the file.

### Multi-language support *(planned / partial)*
| Feature | Status |
|----------|--------|
| python | ⚠️ In progress |
| .NET | Next |
| JavaScript/typescript |  Planned |
| rust |  Planned |
| Mojo | 📝 Considered  |
| Docker | 📝 Condidered |
| Kotlin/java |  TBD  |
| C/C++ |  TBD  |
| lua |  TBD  |
| GO |  TBD  |
| GDSsript |  TBD  |

### Python Workspace Configuration
**available python package/environment managers**

- `uv`
- `pip`
- `poetry`
- `hatch`
- `pixi`
- `conda`
- `mamba`
- `pipenv`
- `virtualenv`
- `pdm`

**Available python frameworks/templates**

- `Django` 
(project initialisation app name selecion and a first migration)
- `PySide6`
(basic gui app example build programmatically and folder structure)
- `Jupyter Notebooks`
(basic notebook template for easy copying)
- `Marimo Notebooks`
(basically same as jupyter + readme for instructions)
- `Pyscript`
(html css and python script + readme for instructions)
- `PyTest`
(library intallation as dev dependency if allowed by the packge manager Tests filder creation and little boilerplates files)
- `FastApi`
- `Streamlit`
- `Flask`
- `Tkinter/CustomTkinter(Ctk)` choice and bootstrap af a basic gui
- `PythonTelegramBot(PTB)` bootstrap if a simple async answet bot 
- `Discord.py` basic sample disxord bot as instructrd by Discord developer portal
---

## development Screenshots


<img width="1705" height="970" alt="Screenshot 2026-06-17 at 15 50 10" src="https://github.com/user-attachments/assets/67850eb0-0b2d-420c-bad2-2f522630ce0d" />
17/06/26

<img width="882" height="790" alt="Screenshot 2026-06-17 at 15 44 42" src="https://github.com/user-attachments/assets/16cf70d1-8e58-4a51-b825-4e7e40a8b126" />


06/07(2026
<img width="882" height="510" alt="Screenshot 2026-07-06 at 20 48 24" src="https://github.com/user-attachments/assets/9720e487-dbf1-4191-8e09-03104efb31ed" />


23/08/2026

<img width="882" height="900" alt="Screenshot 2026-08-23 at 18 37 41" src="https://github.com/user-attachments/assets/7e94f69f-45e9-4e76-8cc2-2b9d43d32a8a" />

---

### Django support:

 <img width="768" height="788" alt="Screenshot 2026-08-24 at 16 31 24" src="https://github.com/user-attachments/assets/1b148d64-6b56-411d-890f-21f4090dce2d" />


<img width="1552" height="1149" alt="Screenshot 2026-08-23 at 19 00 32" src="https://github.com/user-attachments/assets/c6593a17-01bf-422d-9ae9-5b496ab21afa" />

incompatible package managers for specific frameworks are shown:

<img width="882" height="900" alt="Screenshot 2026-08-23 at 18 38 31" src="https://github.com/user-attachments/assets/29c164da-6488-492d-a0cc-172f33dfbba1" />

tooltips 🙂

<img width="598" height="107" alt="Screenshot 2026-08-23 at 18 39 08" src="https://github.com/user-attachments/assets/7c3616d7-23b5-4cd0-9fd2-9754d1d0ba1f" />

macOS native menubar support:

<img width="281" height="30" alt="Screenshot 2026-08-23 at 18 49 10" src="https://github.com/user-attachments/assets/dd8accd0-db24-4524-9753-389c18a736af" />

easy locate your files:

<img width="320" height="131" alt="Screenshot 2026-08-23 at 18 54 52" src="https://github.com/user-attachments/assets/594f3f03-6043-4c24-8269-b62ccb78feb0" />


### both dark and Light theme available:

<img width="882" height="900" alt="Screenshot 2026-09-21 at 12 14 23" src="https://github.com/user-attachments/assets/c5beb8bb-0081-46c9-b828-b584f22619ba" />
<img width="882" height="900" alt="Screenshot 2026-09-21 at 12 14 40" src="https://github.com/user-attachments/assets/96a4c9cf-b884-4dd9-aed6-4b1513bb4539" />



---

## Installation

### Requirements

- Python 3.13.5+
- PySide6
- pyobjc on OS X (on legacy versions)
- qtdarktheme ( on legacy versions)
- tomlkit
- cookiecutter
- platformdirs 
- loguru

### Clone the project

```bash/zsh
git clone https://github.com/yourname/reapyset.git
cd reapyset/src
```

### Install dependencies
using uv (recommended)
```bash/zsh
uv sync
```

or using pip (make sure to activate your virtual environment first)

```bash/zsh
pip install -r requirements.txt
```

### Run
using uv (recommended)
```bash/zsh
uv run python -m ReapySet.main
```

or

```bash/zsh
python -m ReapySet.main
```

To run ReapySet from source, ensure the following flag is enabled in `config.py`:

```python
DEV_ALLOW_RUN_FROM_SOURCE: bool = True
```
---

## Project Status

Current development state:


---

## Roadmap

- [X] Better UI and UX
- [X] Python frameworks support
- [ ] keyboard navigation
- [ ] GitHub project import (It's surprisignly extremely harder than expected)
- [ ] CookieCutter Boilerplates support (i hate writing those)
- [X] Per-language configuration presets
- [ ] JavaScript & .NET support
- [ ] Better view on Linux / Windows 
- [ ] Command line version

---

## Philosophy

ReapySet tries to stay:

- **fast** → minimal clicks
- **Simple** → opinionated defaults
- **Modern** → clean desktop UX across platforms, eliminating the pain of having different commands for pwsh and bash
- **Developer-first** → less setup, more coding
- **Sovreign** →  Made by EU Developers mainly for EU developers
- **Cozy** →  cute greetings, about IT, European and lgbtq civil rights and history, always comfy ✨


## AI Usage:

Reapyset remains human:
- no automated commits
- no blackbox implementations
- no vibecoding
- no freeroaming agents

AI usage is restricted to:
- Refactor names across the codebase (wherever IDEs strugge to)
- Learning by explaing the Qt's & other libraries documentation
- repetitive jobs (such as writing down dozen of RGB colours list given the pallette and Qss whose aren't really an art)
- helping to trasform hardcoded strings into TOML keys for localisation
( all localisations aside Roman Latin one are human made)


---

## Contributing

ReapySet is my first major project, and as a beginner/junior developer, I know there is always room for optimization, refactoring, and improvements. The code isn't perfect, but it works, and I'm proud of it 

If you see something that can be improved, written better, or optimized:
* Feel free to open an Issue to discuss it.
* Submit a PR!❤️ I’m highly open to feedback, code reviews, and learning from more experienced developers. (@ _ @)ゝ


---

## License & Commercial Usage

ReapySet is a **source-available** project. 

* **Non-Commercial Use:** You are free to view, modify, and compile the software from source or use it uncompiled for personal, educational, or non-commercial purposes.
* **Commercial Use:** If you are using ReapySet within a company, for commercial projects, or to generate revenue, you are required to purchase a commercial license.


* **Software Integrity & Visual Assets Protection:**
All graphical user interface (GUI) elements, visual assets, brand identifiers, and hardcoded artistic or identity displays—including, but not limited to, the flag rendered via QPainter, or the icon are protected components of this software.
 You are strictly prohibited from removing, hiding, obscuring, or altering these visual elements in any modification, fork, or compiled version of the software.
 Any attempt to bypass, comment out, or disable the code responsible for rendering these assets will result in the immediate and automatic revocation of your license to use, view, or modify this software. Any subsequent use will be treated as an intentional copyright infringement and a violation of technical protection measures.


Pre-compiled binaries are available for a symbolic price to support the development and maintenance of the project.:)

* ~~[Buy a Pre-compiled Binary / Commercial License here]~~ (Coming Soon)

*Note on Qt:* ReapySet is built using PySide6. The source code of ReapySet is distributed under a proprietary source-available license, while the PySide6/Qt binaries adhere to the **LGPLv3** license.
---

## Why Source-Available and not fully Open Source? (FAQ)

**TL;DR:** I’m testing if software development can become my full-time career, or if I should go back to medical school. Buying a license directly supports this journey.

Here is the long story:
ReapySet is my first major, serious software project. I poured time and passion into crafting this tool  

Instead of going the traditional FOSS (Free and Open Source) route, I chose a **source-available / paid binary model** for two main reasons:

1. **Sustainability & Career Pivot:** I want to see if independent software development can be a viable career path for me. If this experiment fails, I’ll likely have to pivot back to medical school -_-.
 Charging a symbolic price helps me measure the actual market value of my work and maybe sustain development❤️.
2. **Transparency:** If you just want to review the code, learn from it, or use it for your personal indie projects, you can compile it from source for free. But if you use it to make your commercial workflow faster, contributing a small fee keeps the project alive.

I believe developers should be compensated for building good tools. If you share this vision, thank you for supporting an independent EU developer!

