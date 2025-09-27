# Text-to-Speech Converter 🔊

A simple yet powerful Python script that converts text from a file into a high-quality audio file (`.mp3`) using Google's Text-to-Speech API.

This tool is perfect for creating audio versions of articles, notes, or any written content you'd rather listen to.



[Image of a sound wave]


## Features ✨

-   **Simple to Use**: Just add your text to a file and run the script.
-   **High-Quality Audio**: Leverages the `gTTS` library for clear and natural-sounding speech.
-   **UTF-8 Support**: Correctly handles a wide range of characters and symbols.
-   **Customizable**: Easily change the input file name or output language directly in the code.

---

## Setup & Usage 🚀

Follow these steps to get the script running on your machine.

### Step 1: Clone the Repository
```bash
git clone [https://github.com/pri-sin/text-to-speech-py.git]
cd text-to-speech-py
```

### Step 2: Install Dependencies
This project relies on the `gTTS` library. It's best practice to use a virtual environment.

1.  Create a `requirements.txt` file and add the following line:
    ```
    gTTS
    ```
2.  Install the requirements:
    ```bash
    pip install -r requirements.txt
    ```

### Step 3: Prepare Your Text
Create a file named `speech.txt` in the same directory. Write or paste the text you want to convert into this file.

```
your-repository-name/
├── tts.py
└── speech.txt
```

### Step 4: Run the Script
Execute the script from your terminal.

```bash
python tts.py
```

The script will generate an audio file named `speech.mp3` in the project directory.

---

This is a basic script that can be expanded in many ways:

-   Add command-line arguments to specify the input file, output file, and language.
-   Support other file formats like `.pdf` or `.docx`.
-   Build a simple graphical user interface (GUI) using Tkinter or PyQt.
