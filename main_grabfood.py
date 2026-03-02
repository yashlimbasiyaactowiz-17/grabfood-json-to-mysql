import time
from grabfood_json_parser import load_json_files, parse_data # grabfood_json_parser module
from grabfood_DB import insert_batch # grabfood_DB module

 # path of the json files
PATH = r'C:\Users\yash.limbasiya\Desktop\grab_food_pages'


def main():# main function
    start = time.time() # starting time 
    raw_data = load_json_files(PATH) # form grabfood_json_parser
    restaurants = parse_data(raw_data) # form grabfood_json_parser
    insert_batch(restaurants) # form grabfood_DB
    end = time.time()
    print("Data inserted successfully!") 
    print("Execution Time:", end - start, "seconds") # ending time


main()