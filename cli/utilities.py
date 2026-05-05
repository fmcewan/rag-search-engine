import json

'''
Parameters: a filepath pointing to a json file.
Returns: a dictionary containing the json data. 
'''
def load_json_data(filepath):
    
    with open(f"{filepath}", "r") as file:
        json_data = json.load(file)

    return json_data
