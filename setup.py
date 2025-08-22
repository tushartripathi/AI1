from setuptools import setup, find_packages
from typing import List


from typing import List

def get_requirements(filename: str = "requirements.txt") -> List[str]:

    requirement_lst: List[str] = []

    try:
        with open(filename, "r") as file:
            lines = file.readlines()
            for line in lines:
                requirement = line.strip()
                # Ignore empty lines and '-e .' or similar
                if requirement and not requirement.startswith("-e ."):
                    requirement_lst.append(requirement)
    except FileNotFoundError:
        print(f"{filename} file not found")

    return requirement_lst



setup(
    name="sample_project",  # Replace with your package name
    version="0.1.0",  # Version number
    author="Your Name",
    author_email="tuhsr#gmail.com",
    description="A small example Python package",
    long_description_content_type="text/markdown",
    packages= find_packages(),  # Automatically find all packages in your project
    install_requires= get_requirements(),
    
)
