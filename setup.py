from setuptools import setup, find_packages

setup(
    name='space_defender',
    version='1.0.0',
    description='Un juego arcade de defensa espacial',
    author='Tu Nombre',
    author_email='tu_email@ejemplo.com',
    packages=find_packages(),
    install_requires=[
        'pygame==2.5.2',
    ],
    python_requires='>=3.7',
    entry_points={
        'console_scripts': [
            'space-defender=main:main',
        ],
    },
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Education',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
    ],
)