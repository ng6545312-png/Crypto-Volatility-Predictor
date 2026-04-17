from setuptools import find_packages, setup
from typing import List

HYPHEN_E_DOT = '-e .'

def get_requirements(file_path: str) -> List[str]:
    '''
    Ye function requirements ki list return karega
    '''
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        # New lines (\n) ko remove karne ke liye
        requirements = [req.replace("\n", "") for req in requirements]

        # Agar requirements.txt mein '-e .' hai toh use remove karein
        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)
    
    return requirements

setup(
    name='CryptoVolatilityPrediction',
    version='0.0.1',
    author='Neha',
    author_email='your_email@example.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt'),
    description="Machine Learning project for forecasting cryptocurrency market stability[cite: 1, 20]."
)