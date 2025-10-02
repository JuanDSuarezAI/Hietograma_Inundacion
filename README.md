# Hietograma Inundacion

## Overview
The Hietograma Inundacion project is designed to analyze maximum rainfall events for specified stations. It provides tools to fit various statistical distributions to rainfall data, perform goodness-of-fit tests, and calculate return periods. The project aims to assist in understanding rainfall patterns and their implications for flood risk assessment.

## Installation
To set up the project environment, you can use the `environment.yml` file. This file contains all the necessary dependencies. To create the environment, run the following command:

```bash
conda env create -f environment.yml
```

After the environment is created, activate it using:

```bash
conda activate <environment_name>
```

Replace `<environment_name>` with the name specified in the `environment.yml` file.

## Usage
The main functionality is encapsulated in the `eventos_maximos` function located in the `src/modeling.py` file. This function requires a DataFrame containing rainfall data and the name of the station to analyze. 

### Example
```python
import pandas as pd
from src.modeling import eventos_maximos

# Load your data
df = pd.read_csv('path_to_your_data.csv')

# Analyze maximum rainfall events for a specific station
result = eventos_maximos(df, estacion='YourStationName')
print(result)
```

## Utilities
The project includes utility functions in `src/utils.py`, which are used for plotting distributions and formatting results tables. These functions enhance the analysis and visualization of the results obtained from the `eventos_maximos` function.

## Contributing
Contributions to the project are welcome. Please feel free to submit issues or pull requests for any improvements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.