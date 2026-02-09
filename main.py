import pandas as pd
from supabase import create_client, Client

# --- Configuration ---
SUPABASE_URL = ""
SUPABASE_KEY = ""
CSV_FILE = "resources_rows.csv"
TABLE_NAME = "resources"

def update_supabase_dynamically():
    # 1. Read CSV
    df = pd.read_csv(CSV_FILE)
    
    # 2. Identify columns
    # We assume 'id' is the primary key; all other columns will be updated
    all_columns = df.columns.tolist()
    
    if 'id' not in all_columns:
        print("Error: CSV must contain an 'id' column.")
        return

    update_columns = [col for col in all_columns if col != 'id']
    
    # 3. Connect to Supabase
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

    print(f"Updating table '{TABLE_NAME}' with columns: {update_columns}")

    # 4. Iterate and update
    for _, row in df.iterrows():
        row_id = row['id']
        
        # Create a dictionary of {column_name: value} for all columns except id
        update_data = {col: row[col] for col in ["title_english", "description_english"]}
        
        try:
            # The .update() method accepts the entire dictionary dynamically
            supabase.table(TABLE_NAME) \
                .update(update_data) \
                .eq("id", row_id) \
                .execute()
            
            print(f"Successfully updated ID: {row_id}")
            
        except Exception as e:
            print(f"Failed to update ID {row_id}: {e}")

if __name__ == "__main__":
    update_supabase_dynamically()