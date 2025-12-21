from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="text-to-image-generation",
    version="0.1.0",
    author="Sharief9381-tech",
    description="Text-to-Image Generation Through Interacting Prompts using Large Language Models",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Sharief9381-tech/Tex-to-Image-Generation-Through-Interacting-Prompts-using-Large-Language-Models",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.8",
    install_requires=[
        "torch>=2.0.0",
        "torchvision>=0.15.0",
        "transformers>=4.30.0",
        "diffusers>=0.21.0",
        "Pillow>=9.0.0",
    ],
)
