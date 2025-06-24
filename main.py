# Student Name: Christian J. Zamora
# Student ID: 000736051

from modules.address import Address
from modules.hashtable import HashTable
from modules.truck import Truck
from modules.package import Package
import csv
import datetime


def main():
    print("Western Governors University Parcel Service Program\n")

    # Instantiate Hash Table for Packages
    packages_hash_table = HashTable()

    # import packages data
    with open("data/packages.csv", 'r') as csv_file:
        reader = csv.reader(csv_file, delimiter=',')

        # loop through each row in the csv file to capture package data
        for row in reader:
            # store values in row object
            package_id = int(row[0])
            address = row[1]
            city = row[2]
            state = row[3]
            zip_code = row[4]
            delivery_deadline = row[5]
            weight = row[6]
            notes = row[7]

            # initialize package obj using Package class
            package = Package(package_id, address, city, state, zip_code, delivery_deadline, weight, notes)

            # generate hash index and save as attribute
            package.hash_index = int(packages_hash_table.hash_generator(package.id))

            # insert package into Package Hash Table
            packages_hash_table.insert(package)

    # initialize address data list
    address_data = []

    with open("data/addresses.csv", 'r') as csv_file:
        reader = csv.reader(csv_file, delimiter=',')

        # loop through each row in the csv file to capture package data
        for row in reader:
            row_idx = int(row[0])
            name = row[1]
            street_address = row[2]

            address_obj = Address(row_idx, name, street_address)
            address_data.append(address_obj)

    # Distance_Data is a list of lists where each sublist represents a row in the CSV file
    distance_data = list(csv.reader(open("./data/distances.csv")))

    # print(distance_data)

    # create truck fleet
    truck1 = Truck(datetime.timedelta(hours=8, minutes=0, seconds=0), 1, address_data[0].street_address)
    truck2 = Truck(datetime.timedelta(hours=9, minutes=0, seconds=0), 2, address_data[0].street_address)
    truck3 = Truck(datetime.timedelta(hours=10, minutes=0, seconds=0), 3, address_data[0].street_address)

    # assign packages to truck based on notes in package requirements, if any
    truck1.packages = [1, 29, 7, 30, 8, 34, 40, 14, 15, 16, 19, 20, 13, 37, 38, 36]

    truck2.packages = [3, 18, 6, 28, 32, 33, 25, 12, 9, 22, 24, 11, 10, 5, 4, 21]

    truck3.packages = [2, 17, 23, 26, 27, 31, 35, 39]

    truck_fleet = [truck1, truck2, truck3]

    # Assign Truck ID to packages
    for truck in truck_fleet:
        for package_id in truck1.packages:
            result = packages_hash_table.lookup_by_id(package_id)
            if result:
                result.truck_id = truck.truck_id
                result.status = 'In transit'
                packages_hash_table.update(result)

    def find_address(addy):
        for address_ele in address_data:
            if address_ele.street_address == addy:
                return address_data.index(address_ele)
        # if address is not found
        return None

    def calc_distance(address1, address2):
        addy1_idx = find_address(address1)
        addy2_idx = find_address(address2)
        # row value needs to be greater than or equal to column value
        # addy2 is row, addy1 is column
        if addy2_idx >= addy1_idx:
            return float(distance_data[addy2_idx][addy1_idx])

    def find_nearest(current_truck):
        # declare a temp list
        distances = []

        # loop through undelivered packages
        for pkg_id in current_truck.packages:
            current_pkg = packages_hash_table.lookup_by_id(pkg_id)
            if current_pkg.delivery_status != 'Delivered':
                pkg_delivery_address = packages_hash_table.lookup_address(pkg_id)
                distance_between = calc_distance(current_truck.current_address, pkg_delivery_address)

                distances.append(float(distance_between))
            else:
                pass

        # determine shortest distance from undelivered packages
        distance_to_nearest = min(distances)

        nearest_address_index = distances.index(distance_to_nearest)
        return nearest_address_index, distance_to_nearest

    # commence package delivery
    def run_simulation(delivery_truck):
        # packages_hash_table.print_all()
        current_package = None
        total_mileage = 0

        while len(delivery_truck.packages) > 0:
            for pkg in delivery_truck.packages:
                nearest_address_index, shortest_distance = find_nearest(delivery_truck)
                print(nearest_address_index)

                # simulate travel to the nearest address
                # add mileage to truck's mileage
                delivery_truck.mileage += shortest_distance

                # set current package
                current_package = packages_hash_table.lookup_by_index(nearest_address_index)

                # set current package address to current_address
                current_address = current_package.street_address
                current_package.delivery_status = 'Delivered'
                current_package.delivery_time = delivery_truck.current_time

                # replace and persist updated package to hash table
                packages_hash_table.update(current_package)

                # remove ID of current package from truck's load and append to delivered list
                print(current_package.id)
                print(delivery_truck.packages)
                delivery_truck.delivered.append(current_package.id)

            # add mileage from last package on truck back to the hub
            distance_to_hub = calc_distance(current_address, address_data(address_data[0].street_address))
            print('distance back to hub start')
            print(distance_to_hub)
            print('distance back to hub end')
            delivery_truck.mileage += distance_to_hub

            print("Truck " + delivery_truck.truck_id + " departed hub at: " + str(delivery_truck.depart_time))
            print("Truck " + delivery_truck.truck_id + " returned to hub at: " + str(
                datetime.timedelta(hours=distance_to_hub / 18)))
            print("Truck " + delivery_truck.truck_id + " traveled " + str(delivery_truck.mileage) + " miles")
            total_mileage += truck.mileage
            print("Total distance is: " + total_mileage + " miles.")

    for truck in truck_fleet:
        run_simulation(truck)

    def convert_time(time):
        (h, m, s) = user_time.split(":")
        h = int(h)
        m = int(m)
        s = int(s)
        return datetime.timedelta(hours=h, minutes=m, seconds=s)

    # create UI to get user input
    print("Enter [1] to get ALL package FULL details at a specific time")
    print("Enter [2] to get SINGLE package STATUS details at a specific time")
    print("Enter [3] to quit program")
    quit_program = False
    while quit_program is not True:
        try:
            option = int(input("[?]: "))
            if option == 0:
                try:
                    print("stay sweet parakeet")
                    is_quit = False
                except:
                    print("Invalid input, try again")
            elif option == 1:
                try:
                    # take the user input for a time in the correct format, else send error message
                    user_time = input("enter time with format, HH:MM:SS: ")
                    # convert the user input from string to a datetime object
                    converted_time = convert_time(user_time)
                    # take the user input for package ID
                    lookup_id = int(input("enter package ID: "))
                    # search hash table for the package object
                    package = packages_hash_table.search(lookup_id)
                    # print details to the screen
                    print(package.get_details(converted_time))
                except:
                    print("Invalid input, try again")
            elif option == 2:
                try:
                    user_time = input("enter time with format, HH:MM:SS: ")
                    converted_time = convert_time(user_time)
                    # loop through all packages in hash table
                    for element in range(1, 41):
                        package = packages_hash_table.search(element)
                        print(package.get_details(converted_time))
                except:
                    print("Invalid input, try again")
            else:
                print("invalid input, try again")
        except:
            print("invalid input, try again")


# execute simulation
main()
