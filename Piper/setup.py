from setuptools import setup, find_packages

setup(
    name='piper',  # your package name
    version='0.1.0',
    description='Python bindings for Piper TTS',
    author='Author Name',
    author_email='author@example.com',
    packages=find_packages(),
    install_requires=[
        # list dependencies here, e.g. 'numpy', 'torch'
    ],
    python_requires='>=3.8',
)
