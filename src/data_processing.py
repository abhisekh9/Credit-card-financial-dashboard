"""
Data Processing Module for Credit Card Analytics
Handles ETL operations: Extract, Transform, Load
"""

import pandas as pd
import os
from datetime import datetime

class CreditCardDataProcessor:
    """ETL Pipeline for Credit Card Transaction Data"""
    
    def __init__(self, data_dir='data/raw'):
        self.data_dir = data_dir
        self.credit_card_df = None
        self.customer_df = None
        self.merged_df = None
        
    def extract_data(self):
        """Extract data from CSV files"""
        print("=" * 60)
        print("STEP 1: EXTRACTING DATA")
        print("=" * 60)
        
        # Load main datasets
        self.credit_card_df = pd.read_csv(f'{self.data_dir}/credit_card.csv')
        self.customer_df = pd.read_csv(f'{self.data_dir}/customer.csv')
        
        print(f"✓ Loaded credit_card.csv: {self.credit_card_df.shape[0]} records")
        print(f"✓ Loaded customer.csv: {self.customer_df.shape[0]} records")
        
        # Load additional data if exists
        try:
            cc_add = pd.read_csv(f'{self.data_dir}/cc_add.csv')
            cust_add = pd.read_csv(f'{self.data_dir}/cust_add.csv')
            
            # Standardize column names (cc_add has Total_Trans_Ct instead of Total_Trans_Vol)
            if 'Total_Trans_Ct' in cc_add.columns:
                cc_add.rename(columns={'Total_Trans_Ct': 'Total_Trans_Vol'}, inplace=True)
            
            # Append additional data
            self.credit_card_df = pd.concat([self.credit_card_df, cc_add], ignore_index=True)
            self.customer_df = pd.concat([self.customer_df, cust_add], ignore_index=True)
            
            print(f"✓ Loaded cc_add.csv: {cc_add.shape[0]} additional records")
            print(f"✓ Loaded cust_add.csv: {cust_add.shape[0]} additional records")
            print(f"\nTotal after merge: {self.credit_card_df.shape[0]} records")
        except FileNotFoundError:
            print("ℹ No additional data files found")
        
        return self
    
    def transform_data(self):
        """Transform and clean the data"""
        print("\n" + "=" * 60)
        print("STEP 2: TRANSFORMING DATA")
        print("=" * 60)
        
        # Merge datasets
        print("→ Merging credit card and customer data...")
        self.merged_df = pd.merge(
            self.credit_card_df,
            self.customer_df,
            on='Client_Num',
            how='inner'
        )
        print(f"✓ Merged dataset: {self.merged_df.shape[0]} records, {self.merged_df.shape[1]} columns")
        
        # Clean column names
        self.merged_df.columns = self.merged_df.columns.str.strip()
        
        # Convert date columns
        print("→ Converting date formats...")
        self.merged_df['Week_Start_Date'] = pd.to_datetime(
            self.merged_df['Week_Start_Date'],
            format='%d-%m-%Y'
        )
        
        # Create derived columns
        print("→ Creating derived features...")
        
        # Age groups
        self.merged_df['Age_Group'] = pd.cut(
            self.merged_df['Customer_Age'],
            bins=[0, 30, 40, 50, 60, 100],
            labels=['20-30', '30-40', '40-50', '50-60', '60+']
        )
        
        # Income groups
        self.merged_df['Income_Group'] = pd.cut(
            self.merged_df['Income'],
            bins=[0, 35000, 60000, 100000, 250000],
            labels=['Low', 'Medium', 'High', 'Very High']
        )
        
        # Transaction value per transaction
        self.merged_df['Avg_Trans_Value'] = (
            self.merged_df['Total_Trans_Amt'] / 
            self.merged_df['Total_Trans_Vol'].replace(0, 1)
        )
        
        # Credit utilization category
        self.merged_df['Utilization_Category'] = pd.cut(
            self.merged_df['Avg_Utilization_Ratio'],
            bins=[-0.01, 0.3, 0.6, 1.0],
            labels=['Low', 'Medium', 'High']
        )
        
        # Month and quarter
        self.merged_df['Month'] = self.merged_df['Week_Start_Date'].dt.month
        self.merged_df['Month_Name'] = self.merged_df['Week_Start_Date'].dt.strftime('%B')
        
        # Payment status
        self.merged_df['Payment_Status'] = self.merged_df['Delinquent_Acc'].map({
            0: 'Good Standing',
            1: 'Delinquent'
        })
        
        print(f"✓ Created derived features: Age_Group, Income_Group, Avg_Trans_Value, etc.")
        
        # Handle missing values
        print("→ Handling missing values...")
        numeric_columns = self.merged_df.select_dtypes(include=['float64', 'int64']).columns
        self.merged_df[numeric_columns] = self.merged_df[numeric_columns].fillna(0)
        
        categorical_columns = self.merged_df.select_dtypes(include=['object']).columns
        self.merged_df[categorical_columns] = self.merged_df[categorical_columns].fillna('Unknown')
        
        print("✓ Missing values handled")
        
        return self
    
    def load_data(self, output_dir='data/processed'):
        """Load processed data to CSV"""
        print("\n" + "=" * 60)
        print("STEP 3: LOADING DATA")
        print("=" * 60)
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Save processed data
        output_path = f'{output_dir}/merged_data.csv'
        self.merged_df.to_csv(output_path, index=False)
        print(f"✓ Saved processed data to: {output_path}")
        
        # Generate summary statistics
        summary_path = f'{output_dir}/data_summary.txt'
        with open(summary_path, 'w') as f:
            f.write("DATA PROCESSING SUMMARY\n")
            f.write("=" * 60 + "\n\n")
            f.write(f"Processing Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Records: {self.merged_df.shape[0]}\n")
            f.write(f"Total Columns: {self.merged_df.shape[1]}\n\n")
            
            f.write("COLUMN INFORMATION:\n")
            f.write("-" * 60 + "\n")
            f.write(self.merged_df.dtypes.to_string())
            f.write("\n\n")
            
            f.write("NUMERIC SUMMARY:\n")
            f.write("-" * 60 + "\n")
            f.write(self.merged_df.describe().to_string())
        
        print(f"✓ Saved summary statistics to: {summary_path}")
        
        return self
    
    def run_etl(self):
        """Run complete ETL pipeline"""
        print("\n" + "=" * 60)
        print("CREDIT CARD DATA ETL PIPELINE")
        print("=" * 60 + "\n")
        
        self.extract_data()
        self.transform_data()
        self.load_data()
        
        print("\n" + "=" * 60)
        print("ETL PIPELINE COMPLETED SUCCESSFULLY")
        print("=" * 60 + "\n")
        
        return self.merged_df


def get_processed_data(force_refresh=False):
    """
    Get processed data, either from cache or by running ETL
    
    Args:
        force_refresh (bool): If True, rerun ETL pipeline
    
    Returns:
        pd.DataFrame: Processed data
    """
    processed_file = 'data/processed/merged_data.csv'
    
    if os.path.exists(processed_file) and not force_refresh:
        print("Loading processed data from cache...")
        return pd.read_csv(processed_file, parse_dates=['Week_Start_Date'])
    else:
        print("Running ETL pipeline...")
        processor = CreditCardDataProcessor()
        return processor.run_etl()


if __name__ == "__main__":
    # Run ETL pipeline
    processor = CreditCardDataProcessor()
    df = processor.run_etl()
    
    print("\nSample of processed data:")
    print(df.head())
    print(f"\nShape: {df.shape}")
    print(f"\nColumns: {list(df.columns)}")
