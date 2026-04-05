import pandas as pd
from typing import Dict, Any

class DataProcessor:
    @staticmethod
    def load_data(file_path: str) -> pd.DataFrame:
        """Load CSV or Excel file."""
        if file_path.endswith('.csv'):
            return pd.read_csv(file_path)
        elif file_path.endswith(('.xls', '.xlsx')):
            return pd.read_excel(file_path)
        else:
            raise ValueError("Unsupported file format. Please upload CSV or Excel.")

    @staticmethod
    def get_metadata(df: pd.DataFrame) -> Dict[str, Any]:
        """Extract metadata and summary statistics."""
        metadata = {
            "columns": list(df.columns),
            "dtypes": df.dtypes.apply(lambda x: str(x)).to_dict(),
            "row_count": len(df),
            "summary": df.describe(include='all').to_dict(),
            "head": df.head(3).to_dict()
        }
        return metadata

# Singleton instance
data_processor = DataProcessor()
