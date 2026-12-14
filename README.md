# Open AI Installation Guide

[Read the public guide](https://human-centered-computing.github.io/open-ai-installation-guide/).
English is canonical and opens at the root; German, Arabic, Turkish, Kurmanji, Spanish, Japanese and Simplified Chinese have stable links. Arabic is right-to-left. Every edition works without JavaScript; enabling JavaScript adds filters.

Edit shared model metadata in catalog-source.json and update **all eight** locales. The first line of a locale holds the interface fields in the order listed in build.py; the second holds the model notes in catalogue order. Generate with `python3 build.py` and verify with `python3 build.py --check`. Only publisher model cards and official setup documentation are included. No weights or private records belong in this repository.
