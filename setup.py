"""Setup configuration for Site Example Django project."""

from setuptools import find_packages, setup

with open("requirements.txt", encoding="utf-8") as file:
    requirements = file.read()

requirements = requirements.replace("\ufeff", "")

reqs = [requirement.strip() for requirement in requirements.splitlines() if requirement.strip()]
release_notes = """
# Versão 0.1.2

- Primeiro lançamento.
"""

with open("README.md", encoding="utf-8") as f:
    readme_content = f.read()

long_description = readme_content + "\n\n" + release_notes

setup(
    name="site_example_django",
    version="0.1.2",
    packages=[*find_packages(), "drf_base_apps"],
    py_modules=["utils"],
    package_data={
        "": ["drf_base_apps/base_django_static/*", "requirements.txt"],
    },
    install_requires=reqs,
    include_package_data=True,
    license="MIT",
    description="Este é um projeto base em Django voltado para abstrair as camadas de model, view, schemas, admin"
    " e test. O objetivo principal é fornecer uma estrutura sólida para que desenvolvedores possam"
    " começar a desenvolver suas aplicações imediatamente, sem se preocupar com a estruturação básica"
    " do projeto. Contém também swagger para documentação de API e dtt_drf_locust para teste de carga da "
    "plataforma",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Wagner Oliveira",
    author_email="waoliveira@base_django.com",
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
    ],
)
