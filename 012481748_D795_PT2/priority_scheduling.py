import pandas as pd

#Function to merge calls with call priority levels and sort them.
def get_priority_queue(calls_df, call_priority_df):
    merged_df = pd.merge(calls_df, call_priority_df, on="Call Type", how="left")
    sorted_df = merged_df.sort_values(by=['Priority', 'Call ID'], ascending=[True, True])
    sorted_df = sorted_df.reset_index(drop=True)
    return sorted_df