import pandas as pd
def load_and_process_data(filepath="data/dataset.csv",
                          output_path="data/processed_data.csv"):
  """
  Loads the dataset, remove duplicate rows and saves the processed dataset.
  """
  # Load the dataset
  df = pd.read_csv(filepath)
  print(f"Original dataset shape: {df.shape}")

  # Drop duplicate
  df = df.drop_duplicates()
  print(f"Dataset shape after removing duplicates: {df.shape}")

  # Save the processed dataset
  df.to_csv(output_path, index=False)
  print(f"Processed dataset saved to {output_path}")

  return df
