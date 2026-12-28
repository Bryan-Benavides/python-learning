# Line Length

Many Python programmers recommend that each line be fewer than 80 characters. Historically, this guideline developed because most computers could only fit 79 characters on a line in a terminal window. Today we can work with much longer lines on screen, but there are other reasons to stick to the 79-character-per-line standard.

Professional programmers often have several files open on the same screen; sticking to the standard line length lets them see entire lines in two or three files placed side by side on a screen. PEP 8 also recommends limiting all comments to 72 characters per line because some tools that generate documentation automatically for long projects add formatting characters at the beginning of commented lines.

The PEP 8 line-length guidelines are not a hard requirement, and some teams prefer a 99-character limit. Don't worry too much about line length while you are learning, but keep in mind that your collaborators will almost always follow the PEP 8 guidelines. Most editors let you configure a visual guide, usually a vertical line on the screen, that shows where the limits are.

> **Note:** Configure your text editor to always insert four spaces when you press Tab and to show a vertical line that helps you stay within the 79-character limit.
