from setuptools import setup,find_packages
from typing import List


def get_requirements()->List[str]:

    requirement_lst : List[str] = []
    try:
        with open('requirements.txt','r') as f:
            lines = f.readlines()
            #process of each line
            for line in lines:
                requirement = line.strip()
                ## ignore empty space and -e .
                if requirement and requirement != '-e .':
                    requirement_lst.append(requirement)
            
    except FileNotFoundError:
        print("file not found")

    return requirement_lst


setup(
    name="networksecuriy",
    version="0.0.1",
    author="Mohammad Asim",
    author_email="asimkhan16988@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
)