import pandas
import kagglehub
from kagglehub import KaggleDatasetAdapter

file_path = "Renewable_Energy.csv"
file_path2 = "Renewable_Energy.geojson"

dataset_handle = "pinuto/global-energy-generation-and-capacity-imf"

df = kagglehub.load_dataset(KaggleDatasetAdapter.PANDAS,dataset_handle, file_path,

)

df.to_csv('renewable-energy.csv')