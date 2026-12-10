# Dashboard modules

Run `Setup.bat` and `Run_Dashboard.bat` from the repository root. The sidebar opens the three modules.

- **Food Image** accepts a photo of an apple, avocado, banana, orange, or pear and displays the predicted class and model probability.
- **Spam Detector** classifies an English SMS as Spam or Ham.
- **Food Price** estimates a historical retail price for an Indian market in INR per selected unit. It requires the team's saved `encoder.pkl`, `scaler.pkl`, and `best_model.pkl` in `food_price_prediction/models/`. Use the matching files from the same trained pipeline. The dashboard reads the market CSV already tracked under `food_price_prediction/data/`.

Food Price displays setup instructions until the saved files are present. The other two tabs use model files already tracked in the repository.

## Optional evaluation

Run these commands in PowerShell after setup:

```powershell
.\.venv_spam\Scripts\python.exe .\test_spam_detector.py
git lfs pull
.\.venv\Scripts\python.exe .\test_food_images.py
```

Git LFS is required to retrieve the evaluation images. You may also pass a separate test directory with `Apple`, `Avocado`, `Banana`, `Orange`, and `Pear` subfolders to `test_food_images.py`. Both evaluation scripts write CSV reports in the repository root.
