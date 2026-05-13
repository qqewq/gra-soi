from setuptools import setup, find_packages

setup(
    name='gra-soi',
    version='0.1.0',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[
        'numpy>=1.24.0',
        'scipy>=1.10.0',
        'pyyaml>=6.0',
    ],
    extras_require={
        'dashboard': ['streamlit>=1.25.0', 'matplotlib>=3.7.0'],
        'test': ['pytest>=7.0.0'],
        'meta': ['torch>=2.0.0'],
    },
)
