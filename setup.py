import os

from setuptools import setup

version: dict[str, str] = {}

try:
    version_path = os.path.join(os.path.dirname(__file__), 'screenpen', 'version.py')
    with open(version_path, 'r') as version_file:
        exec(version_file.read(), version)  # pylint: disable=exec-used
    print(version)
except Exception:
    version = {'__version__': '0.0.0'}

setup(
    name='screenpen',
    version=version['__version__'],
)
