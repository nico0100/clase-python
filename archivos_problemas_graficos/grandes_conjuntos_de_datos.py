import pandas as pd
import csv

# con PANDAS
def read_csv_in_chunks(file_name):
    for i, chunk in enumerate(pd.read_csv(file_name, chunksize=1000)):
        print("Chunks #{}".format(i))
        print(chunk)

read_csv_in_chunks("big_file.csv")

# con CSV
def read_csv_in_chunks(file_name):
    with open(file_name, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)
        for i, chunk in enumerate(reader):
            print("Chunk #{}".format(i))
            print(chunk)

read_csv_in_chunks("big_file.csv")

### NO CORRERLO, ES DE EJEMPLO PENDEJO ###