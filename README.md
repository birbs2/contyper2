<img src="src/contyper/assets/logo.svg" alt="Ct2 Logo" width="200pt"/>

# About Contyper 2
Contyper 2 (Ct2) is a program that makes it really easy for conlangers to type any characters you might want. It is my attempt at fixing one of my biggest issues while conlanging: Special characters.

I always found it so annoying to copy and paste any character you might want from google. Whether or not it was a simple combining character or perhaps a left-facing arrow, opening up my google doc with all of my special characters or reffering to my charts to copy and paste always felt so clunky to me. 

## Design Principles
The main design principles of contyper are as follows:
 * Ct2 should have low impact, both on the computer and on the user. This means the user shouldn't notice Ct2 if they aren't actively using it.
 * Ct2 should be fully customizable.
 * Ct2 should be fast and easy to use.
 * Ct2 should have complete documentation.

## Contributions
Contributions are more than welcome.

I hope that eventually this program can become an amazing tool for many people. However I can only develop this program for my needs, and guess what others could get out of the program. Contributing to this project is the best way to make sure that as many people as possible can use this program.

If there is a bug I haven't found during testing, if there's a feature that I haven't thought of please submit something to the Issue Tracker. Thank you.

# Installation Instructions
There are two ways to install the Ct2 app. You can download the release directly from this github repo as an exe file, accepting responsibility if you accidentally install a virus (even though I would never do that). Or you could compile the application directly from the source code. It's much easier to download the exe, but if it's a matter of principle you can inspect the source that you compile directly to ensure I'm not sending your keystrokes to the big Marky Zuck.

## Downloading the exe directly from github

to be written...

## Compiling Ct2 from the source code, Windows

### 1. Python
The first step to compiling is ensuring you have Python installed on your computer. For this project, I used python 3.14 so it will definitely compile with that version. To download, visit [here](https://www.python.org/downloads/release/python-31411/). Make sure when going through the installer progress, you add python.exe to PATH.

### 2. Extract the Source Code
Once you have downloaded the ZIP file from github (on the repo main page, "<> Code" → "Download ZIP"), unzip the archive to access the source code inside. Navigate into the project root folder, containing files like `.gitignore` and `main.spec`. Open cmd in that extracted folder by typing `cmd` into the address bar at the top of the file explorer.

### 3. Install dependencies
To install the python dependencies required for Ct2 to compile, run the following commands:
```commandline
py -3.14 -m venv venv
venv\Scripts\activate
```
This creates a virtual environment (venv) that the dependencies will be installed in, and then activates it.
```commandline
python -m pip install -r requirements.txt
```
This line installs all python dependencies.
```commandline
python -m pip install pyinstaller
```
To compile, install pyinstaller.
```commandline
pyinstaller main.spec
```
This final line tells pyinstaller to compile the project using the configurations in the `main.spec` file.

If all is successful, a `dist` folder should be created in this project root. The compiled application should be under `main\Ct2.exe`. To learn about how to use this application, see [the wiki.](https://github.com/birbs2/contyper2/wiki)