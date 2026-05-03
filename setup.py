from setuptools import setup, find_packages

setup(
    name="termcast",
    version="1.0.0",
    description="Lightweight Terminal Recording & Demo Engine",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="gitstq",
    license="MIT",
    python_requires=">=3.8",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=["pyyaml>=5.0"],
    extras_require={
        "gif": ["Pillow>=9.0"],
        "dev": ["pytest>=7.0"],
    },
    entry_points={
        "console_scripts": [
            "termcast=termcast:main",
        ],
    },
)
