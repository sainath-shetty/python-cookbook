import csv

with open('CSVOperations/test.csv','r') as csv_file:
    csv_reader=csv.reader(csv_file)

    next(csv_reader) # skips the header row of the csv file

    for line in csv_reader:
       print(line) # prints the 3rd column of each row in the csv file

with open('CSVOperations/test.csv','r') as csv_file:
    csv_reader= csv.reader(csv_file)

    with open('CSVOperations/test_copy.csv','w',newline='') as wf:
        csv_writer=csv.writer(wf, delimiter='-') # creates a csv writer object with a different delimiter
        for line in csv_reader:
            csv_writer.writerow(line)  

with open('CSVOperations/test_copy.csv','r') as csv_file:   
    csv_reader=csv.reader(csv_file)   # without delimitere the values are not read corectly 
    for line in csv_reader:
        print(line)

with open('CSVOperations/test_copy.csv','r') as csv_file:
    csv_reader=csv.reader(csv_file,delimiter='-') # creates a csv reader object with the same delimiter as the writer object
    for line in csv_reader:
        print(line)

# Dictionary Reader

with open('CSVOperations/test.csv','r') as csv_file:
    csv_reader=csv.DictReader(csv_file) # creates a csv reader object that reads the csv file as a dictionary
    for line in csv_reader:
        print(line) # prints each row as a dictionary with the header as the key and the value as the 
        
with open('CSVOperations/test.csv','r') as csv_file:
    csv_reader=csv.reader(csv_file)
    header=next(csv_reader)
    print("Header:", header) # prints the header of the csv file 

with  open('CSVOperations/test.csv','r') as csv_file:
    csv_reader=csv.DictReader(csv_file)
    header=csv_reader.fieldnames
    with open('CSVOperations/dict_copy.csv','w',newline='') as wf:
        csv_writer= csv.DictWriter(wf, fieldnames=header)
        csv_writer.writeheader() # writes the header to the csv file
        for line in csv_reader:
            print(line)
            csv_writer.writerow(line) 

# Selective writing to dict csv file

with  open('CSVOperations/test.csv','r') as csv_file:
    csv_reader=csv.DictReader(csv_file)
    header=['name','address']
    with open('CSVOperations/dict_copy.csv','w',newline='') as wf:
        csv_writer= csv.DictWriter(wf, fieldnames=header, extrasaction='ignore') # instead of del line['age] we can use extrasaction='ignore' to ignore the extra keys in the dictionary that are not in the fieldnames list
        csv_writer.writeheader() # writes the header to the csv file
        for line in csv_reader:
            # del line['age'] # deletes the age key from the dictionary otherwise it will give an ValueError since the fieldnames do not match the keys in the dictionary
            print(line)
            csv_writer.writerow(line) 
