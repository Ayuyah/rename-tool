from setuptools import setup

setup(
    name="rename-tool",
    version="1.0.0",
    py_modules=["rename"],
    entry_points={
        "console_scripts": [
            "rename-tool=rename:main",
        ],
    },
)
