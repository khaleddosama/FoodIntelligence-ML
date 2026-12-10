# FoodIntelligence-ML

The Windows dashboard brings together fruit image classification, English SMS spam detection, and historical food price estimation for India. It uses the team's trained models for inference.

## Run the dashboard on Windows

Install 64-bit Python 3.11 with Tcl/Tk. From the repository root, run these commands in PowerShell:

```powershell
.\Setup.bat
.\Run_Dashboard.bat
```

Setup installs the dependencies in three local virtual environments so each saved model can use its compatible scikit-learn version. It also downloads the NLTK English stopwords used by the spam classifier. Setup requires internet access.

The image tab accepts your own fruit photos. The spam tab accepts English SMS text. See the [dashboard guide](app/README_GUI.md) for the food price model files and optional evaluation commands.
