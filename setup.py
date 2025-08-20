import os
from setuptools import setup, find_packages

def read_readme():
    try:
        with open("README.md", "r", encoding="utf-8") as fh:
            return fh.read()
    except:
        return "OrapyChart - Chart library based on PyECharts for Flask applications"

setup(
    name="orapy-chart",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="OrapyChart - Chart library based on PyECharts for Flask applications",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Framework :: Flask",
    ],
    python_requires=">=3.7",
    install_requires=[
        "Flask>=2.0.0",
        "pyecharts>=1.9.0",
        "pandas>=1.3.0",
        "requests>=2.25.0",
        "pydantic>=1.8.0",
        "snapshot-selenium>=0.0.2"
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-flask>=1.0",
            "black>=21.0",
            "flake8>=3.8"
        ]
    },
    include_package_data=True,
    zip_safe=False,
)