def minLength(barcode):
   for size in range(1, len(barcode)+1):
      if match(barcode, size):
         return size
         break

def match(barcode, size):
   chunks = chunk(barcode, size)
   for i in range(size-(len(chunks[-1]))):
      chunks[-1].append('?')
   numColorsColumns = []
   for j in range(size):
      col_j = [row[j] for row in chunks]
      colors_j = set(col_j) - {"?"}
      numColorsColumns.append(len(colors_j))
   allNums = all(list(map(lambda x: (x in (0, 1)), numColorsColumns)))
   return allNums

def chunk(lst, n):
   return [lst[i:i + n] for i in range(0, len(lst), n)]

def countMins(barcodes):
   count = 0
   for barcode in barcodes:
      count += minLength(barcode)
   return count

if __name__ == '__main__':
   with open('04.in', 'r') as f:
      inputText = f.read()
   barcodes = list(map(lambda line: list(line), inputText.split()))
   print(countMins(barcodes))