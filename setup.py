from setuptools import setup


setup(
    name="aman_recognizer",
    version="0.0.1",
    author="Aman Programmer",
    author_email="ay12121230@gmail.com",
    packages=["aman_recognizer"],
    description="aman_recognizer is a cutting-edge Python package that provides the fastest speech recognition system alongside a powerful text-to-speech (TTS) solution.",
    long_description="aman_recognizer is an open-source Python package designed to revolutionize speech-based applications. Featuring the fastest speech recognition system, it accurately transcribes spoken words into text with exceptional speed and precision.\n\nIn addition to its advanced recognition capabilities, the package offers a robust text-to-speech (TTS) system, enabling seamless conversion of text into natural-sounding audio.",
    install_requires=["selenium", "webdriver_manager", "chromedriver_autoinstaller", "mtranslate"],
    python_requires=">=3.6"
)