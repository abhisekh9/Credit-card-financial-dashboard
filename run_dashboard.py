"""
Main script to run the Credit Card Analytics Dashboard
"""

import os
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.data_processing import CreditCardDataProcessor
from src.dashboard import app

def main():
    """Main function to run the dashboard"""
    print("\n" + "=" * 70)
    print(" " * 15 + "CREDIT CARD ANALYTICS DASHBOARD")
    print("=" * 70 + "\n")
    
    # Check if processed data exists, if not run ETL
    if not os.path.exists('data/processed/merged_data.csv'):
        print("Running ETL pipeline for the first time...\n")
        processor = CreditCardDataProcessor()
        processor.run_etl()
        print("\n")
    
    print("Starting dashboard server...")
    print("=" * 70)
    print("\n🚀 Dashboard is running at: http://127.0.0.1:8050")
    print("\n📊 Open your browser and navigate to the URL above")
    print("\n⏹️  Press CTRL+C to stop the server\n")
    print("=" * 70 + "\n")
    
    # Run the app
    app.run_server(debug=True, host='127.0.0.1', port=8050)

if __name__ == "__main__":
    main()
