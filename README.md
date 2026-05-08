# Cookiecutter for Python Projects  
This is just a little cookiecutter that I use for my Python projects.
It generates a project repository with the following structure:  
```.txt  
project_slug/  
├─ docs/  
├─ CHANGELOG.md  
├─ README.md  
├─ pyproject.toml  
├─ requirements.txt  
├─ requirements-dev.txt  
├─ src/  
│  ├─ project_slug/  
│  │  ├─ __init__.py  
├─ tests/  
│  ├─ __init__.py  
```  
  
Of course, you can make changes as you wish.
  
## Usage  
To use, install `cookiecutter` using your preferred installer. Then, if
you cloned this repository, run
`cookiecutter path\to\cookiecutter-python` or, you may tell
`cookiecutter` to use this GitHub repository with
`cookiecutter gh:kam-bit16/cookiecutter-python`. This commands can be
done programmatically in Python as well!
