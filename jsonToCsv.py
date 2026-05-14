import json
import csv
from collections import defaultdict

jsonFile = r"C:\Users\revan\Desktop\licensePlate\license plate ocr.v7i.coco\train\_annotations.coco.json"
outputFile = r"C:\Users\revan\Desktop\licensePlate\license plate ocr.v7i.coco\train\labels.csv"

with open(jsonFile, "r", encoding="utf-8") as f:
    data = json.load(f)

# categoryId -> Character
categories = {category["id"]: category["name"] for category in data["categories"]}

# imageId -> fileName
images = {image["id"]: image["file_name"] for image in data["images"]}

# annotations by imageId
annotationsByImage = defaultdict(list)
for annotation in data["annotations"]:
    annotationsByImage[annotation["image_id"]].append(annotation)

# save CSV file
with open(outputFile, "w", encoding="utf-8", newline="") as csvFile:
    writer = csv.writer(csvFile)

    for imageId, annotations in annotationsByImage.items():
        # sort by X coordinate
        sortedAnnotations = sorted(annotations, key=lambda annotation: annotation["bbox"][0])

        # Reconstruct 
        text = "".join(categories[annotation["category_id"]] for annotation in sortedAnnotations)

        # Get image path
        imagePath = images[imageId]

        writer.writerow([imagePath, text])

print(f"Guardado en {outputFile}")