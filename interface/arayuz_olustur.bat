@echo off
title EXE Build Script

pyinstaller --onefile --windowed ^
--icon=logo.ico ^
--hidden-import=sklearn ^
--hidden-import=sklearn.svm ^
--hidden-import=sklearn.feature_extraction ^
--hidden-import=sklearn.feature_extraction.text ^
--add-data "model.pkl;." ^
--add-data "vectorizer.pkl;." ^
--add-data "logo.png;." ^
arayuz.py

pause
