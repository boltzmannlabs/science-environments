import pandas as pd
df = pd.read_csv('/home/boltzmann10/.sci/workspace/outputs/ig_output.csv')
print('shape:', df.shape)
print('columns:', list(df.columns))
print(df.head(3).to_string())
