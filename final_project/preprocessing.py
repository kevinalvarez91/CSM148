import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import webbrowser
import os


pd.set_option('display.max_columns', None)
pd.options.display.max_colwidth = 500
pd.options.display.max_rows = 100

df = pd.read_csv("hf://datasets/maharshipandya/spotify-tracks-dataset/dataset.csv")


html_path = os.path.abspath("data_preview.html")
df.to_html(html_path)
webbrowser.open("file://" + html_path)

# print or inspect the data

# print(df.head())
