import csv
from modules.hashtable import HashTable
from modules.package import Package


class Utils:
    # Create generic method to perform multiple operations
    @staticmethod
    def import_data(filename):
        temp_list = []
        with open(filename, 'r') as csv_file:
            reader = csv.reader(csv_file, delimiter=',')

            for row in reader:
                temp_list.append(row)

        return temp_list

