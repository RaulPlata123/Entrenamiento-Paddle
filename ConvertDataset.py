import csv

inputCsv = r"C:\Users\revan\Desktop\licensePlate\license plate ocr.v7i.coco\valid\labels.csv"
outputTxt = r"C:\Users\revan\Desktop\licensePlate\license plate ocr.v7i.coco\valid\labels.txt"

with open(inputCsv, "r", encoding="utf-8") as fileIn, \
     open(outputTxt, "w", encoding="utf-8") as fileOut:

    reader = csv.reader(fileIn)

    for row in reader:
        fileOut.write(f"{row[0]}\t{row[1]}\n")
