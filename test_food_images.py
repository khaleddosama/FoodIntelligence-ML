import sys
import csv
from pathlib import Path
from collections import Counter

sys.dont_write_bytecode = True
root = Path(__file__).resolve().parent
test = root / 'food_image_classification/data/processed/fruits_5_classes_70_15_15/Test'
if len(sys.argv) > 1:
    test = Path(sys.argv[1])
if not test.is_dir():
    sys.exit(f'Test directory not found: {test}')
sys.path.insert(0, str(root))
from food_image_classification.predict import predict_image
labels = ['Apple', 'Avocado', 'Banana', 'Orange', 'Pear']
counts = Counter()
errors = []
rows = []
for label in labels:
    folder = test / label
    if not folder.is_dir():
        sys.exit(f'Missing class folder: {folder}')
    paths = sorted(p for p in folder.rglob('*') if p.suffix.lower() in {'.jpg', '.jpeg', '.png', '.webp', '.bmp'} and p.is_file())
    if not paths:
        sys.exit(f'No images: {folder}')
    print(f'Testing {label}: {len(paths)} images...', flush=True)
    for path in paths:
        try:
            predicted, probability = predict_image(path)
            counts[label, predicted] += 1
            rows.append([str(path.relative_to(test)), label, predicted, probability, 'correct' if label == predicted else 'incorrect'])
        except Exception as exc:
            errors.append((label, path.name, str(exc)))
            rows.append([str(path.relative_to(test)), label, '', '', f'ERROR: {exc}'])
print('\nClass        Tested  Correct  Wrong  Errors  Accuracy')
for label in labels:
    n = sum(v for (a,b),v in counts.items() if a == label)
    c = counts[label,label]
    e = sum(a == label for a,_,_ in errors)
    print(f'{label:12} {n:6} {c:8} {n-c:6} {e:7} {100*c/n if n else 0:8.2f}%')
n = sum(counts.values()); c = sum(counts[a,a] for a in labels)
print(f'Overall: {c}/{n} correct; accuracy: {100*c/n:.2f}%' if n else 'No successful predictions')
print(f'Processing errors (excluded from accuracy): {len(errors)}')
columns = labels + sorted({b for a,b in counts} - set(labels))
print('\nConfusion matrix (rows=actual, columns=predicted)')
print(f'{"Actual":12}' + ''.join(f'{b:>10}' for b in columns))
for a in labels:
    print(f'{a:12}' + ''.join(f'{counts[a,b]:10}' for b in columns))
output = root / 'food_image_test_results.csv'
with output.open('w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerow(['image','actual','predicted','model_probability','status'])
    writer.writerows(rows)
print(f'\nFull results (including wrong images and errors): {output}')
sys.exit(1 if errors else 0)
