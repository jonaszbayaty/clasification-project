from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
def dataimport():
    project_path = Path(__file__).resolve().parent.parent
    folder_data = project_path / "data"
    data_test = pd.read_csv(folder_data / 'mnist_test.csv')
    return project_path, folder_data, data_test
