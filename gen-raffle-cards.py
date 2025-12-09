#! /usr/bin/env python3

import os
import pathlib
import random
import subprocess

print("Enter the number of winning cards:")
number_of_winnings = input()
print("Enter the number of main winning cards (main winning raffle):")
number_of_main_raffle_cards = input()
print("Enter the total number of cards:")
number_of_cards = input()

postamble = r"""
\end{document}"""

preamble = r"""\documentclass[raffle,grid]{flashcards}
\usepackage{wasysym}
\usepackage{graphicx}

\cardfrontstyle{empty}
% \cardbackstyle{empty}
\usepackage{geometry}
\geometry{
        a4paper,
        total={210mm,297mm},
        left=0mm,
        top=0mm,
}
%
\begin{document}"""


def winning_card(num):
    template = r"""
\begin{{flashcard}}{{\hspace{{-0.6em}}\includegraphics[height=70mm,angle=90]{{raffle-rear.pdf}}}}
    \begin{{tabular}}{{c}}
    {{\huge\smiley{{}}}}\\
    \vspace{{0.5em}}
    Tento los \textbf{{vyhrává}} \\
    cenu \textbf{{č.{num} }}
    \end{{tabular}}
\end{{flashcard}}"""
    return template.format(num=num)


LOSING_PHRASES = []
with open("./losing-card-phrases.txt", "r") as f:
    for line in f.readlines():
        LOSING_PHRASES.append(line.strip())


def losing_card():
    template = r"""
\begin{{flashcard}}{{\hspace{{-0.6em}}\includegraphics[height=70mm,width=42.15mm,angle=90]{{raffle-rear.pdf}}}}
    \begin{{tabular}}{{c}}
    {{\huge\frownie{{}}}}\\
    \vspace{{0.5em}}
    Tento los \textbf{{nevyhrává}} \\
    \vspace{{0.5em}}
    \begin{{minipage}}{{0.8\textwidth}}
    \begin{{center}}
        {phrase}
    \end{{center}}
    \end{{minipage}}
    \end{{tabular}}
\end{{flashcard}}"""
    phrase = random.choice(LOSING_PHRASES)
    return template.format(phrase=phrase)


def main_raffle_card(num):
    template = r"""
\begin{{flashcard}}{{\hspace{{-0.6em}}\includegraphics[height=70mm,angle=90]{{raffle-rear.pdf}}}}
    \begin{{tabular}}{{c}}
    {{\huge\smiley{{}}}}\\
    \vspace{{0.5em}}
    \begin{{minipage}}{{0.8\textwidth}}
    \begin{{center}}
        Tento los \textbf{{postupuje}} do slosování o hlavní ceny tomboly s \textbf{{č.{num}}}\\
    \end{{center}}
    \end{{minipage}}\\
    \vspace{{0.5em}}
    \begin{{minipage}}{{0.8\textwidth}}
    \begin{{center}}
        Slosování proběhne ve \textbf{{23:15}} v \textbf{{hlavním sále}}
    \end{{center}}
    \end{{minipage}}
    \end{{tabular}}
\end{{flashcard}}"""
    return template.format(num=num)


source = r"""
"""
source += preamble

for i in range(int(number_of_winnings)):
    source += winning_card(i + 1)

for i in range(int(number_of_main_raffle_cards)):
    source += main_raffle_card(i + 1)

for i in range(
    int(number_of_cards) - int(number_of_winnings) - int(number_of_main_raffle_cards)
):
    source += losing_card()

source += postamble

if not os.path.exists("cards.tex"):
    pathlib.Path("cards.tex").touch()

with open("cards.tex", "r+") as f:
    f.truncate(0)
    f.write(source)

subprocess.run(["tectonic", "cards.tex"])
