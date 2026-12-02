from data_import.dataimport import dataimport
from find_and_visualize_num.FindNum import find_num
from find_and_visualize_num.VisualiseNum import visualize_num
import matplotlib.pyplot as plt

def main():
    project_path, folder_data, data_test = dataimport()
    row = find_num(data = data_test)
    genImg = visualize_num(row = row)

if __name__ == "__main__":
    main()
