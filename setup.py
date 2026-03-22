from setuptools import setup, find_packages

setup(
    name="agent-tool-evaluation-docs",
    version="0.1.0",
    description="Comprehensive documentation for agent tool evaluation functionality",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Your Name",
    author_email="your.email@example.com",
    url="https://github.com/venturevd/agent-tool-spec",
    packages=find_packages(),
    install_requires=[
        "agent-tool-spec",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
)