from matplotlib.pylab import number
import pandas as pd
from pathlib import Path
from data_import.dataimport import dataimport
   
def find_num(data):
    while True:
        number = int(input('podaj cyfre od 0 do 9: '))
        if number < 0 or number > 9:
            print('plik csv nie przyjmuje takiej wartosci. Sprobuj ponownie.')
            continue
        else:
            match = data[data.iloc[:,0] == number]
            row = match.sample(1).iloc[0, 1:].values
            return row
    