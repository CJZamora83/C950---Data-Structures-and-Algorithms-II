# Student Name: Christian Zamora
# Student ID #: 000736051

import csv
import datetime
import time
import re
from modules.hashtable import ChainingHashTable
from modules.package import Package
from modules.truck import Truck


def log_truck_data(truck, truck_num):
    # This function calculates and formats the metrics for a given truck.

    # 1 hour => 3600 seconds
    drive_time = truck.time.total_seconds() / 3600 - truck.depart_time.total_seconds() / 3600

    # Use a recent date as the base date for Departure and Return Time
    # Replace with the actual recent date you want to use
    base_date = datetime.datetime(2025, 6, 11).date()

    # Add the base date to the departure and return time and format them to include date and time information
    departure_time = datetime.datetime.combine(base_date, datetime.datetime.min.time()) + truck.depart_time
    return_time = datetime.datetime.combine(base_date, datetime.datetime.min.time()) + truck.time
    departure_time_str = departure_time.strftime('%Y-%m-%d %H:%M:%S')
    return_time_str = return_time.strftime('%Y-%m-%d %H:%M:%S')

    truck_data = (
        f"\nTruck #{truck_num} Results:\n"
        f"Departure Time: {departure_time_str}\n"
        f"Return Time: {return_time_str}\n"
        f"Itinerary Time: {drive_time:.2f} hours\n"
        f"Total Mileage: {truck.miles:.1f} miles\n"
    )
    return truck_data


# Initialize HashTable
package_hash = ChainingHashTable()


def status_update(self, time_change):
    # updates package status based on current time
    # If the delivery time of the package is None, set the status to "At the hub"
    if self.delivery_time is None:
        self.status = "At the hub"
    # If the current time is before the departure time of the package, set the status to "At the hub"
    elif time_change < self.departure_time:
        self.status = "At the hub"
    # If the current time is before the delivery time of the package, set the status to "En route"
    elif time_change < self.delivery_time:
        self.status = "En route"
    # If the current time is after the delivery time of the package, set the status to "Delivered"
    else:
        self.status = "Delivered"
        # If the package ID is 9, update the street and zip code based on the current time
        if self.pid == 9:
            if time_change > datetime.timedelta(hours=10, minutes=20):
                self.street_address = "410 S State St"
                self.zipcode = "84111"
            else:
                self.street_address = "300 State St"
                self.zipcode = "84103"


# Load CSV data
# 2-dimension lists where each nested list represents row
address_data = list(csv.reader(open("./data/addresses.csv")))

# 2-dimension lists where each nested list represents row
distance_data = list(csv.reader(open("./data/distances.csv")))

# Load package data from a CSV file and stores it in a hash table.
# NOTE: this is not in a defined function since it executes only once throughout entire lifecycle of the program

with open("data/packages.csv") as packages:
    # Create a CSV reader object
    package_info = csv.reader(packages, delimiter=',')

    # Iterate over each row in the CSV file
    for package in package_info:
        # Extract the package details from the row
        pid = int(package[0])
        address = package[1]
        city = package[2]
        state = package[3]
        zipcode = package[4]
        delivery_deadline = package[5]
        weight = package[6]
        notes = package[7]
        status = "At the Hub"
        # Create a Packages object with the extracted details
        p = Package(pid, address, city, state, zipcode, delivery_deadline, weight, notes, status)
        # Insert the Packages an object into the hash table
        package_hash.insert(pid, p)


# package_hash.print_table()


def assign_packages(truck, truck_id):
    # This function assigns a truck ID to each package loaded on the truck.
    # It also updates the package in the hash table to reflect the new truck ID assignment.
    # Iterate over each package in the truck's packages
    for package_id in truck.packages:
        # Search for the package in the hash table using the package ID
        package = package_hash.search(package_id)
        # If the package is found, assign the truck ID to the package
        if package:
            package.truckID = truck_id  # Assign the truck ID to the package
            # Update the package in the hash table to reflect the new truck ID assignment
            package_hash.insert(package_id, package)


def addresses(addy):
    # finds the index of a given address in a 2-dimensional list and returns index or None

    # Iterate over each row in the 2-dimensional list
    for row in address_data:
        # If the address is found in the row, return its index
        if addy in row[2]:
            return int(row[0])
    # If the address is not found in any row, the function returns None
    return None


def distance_between(addy1, addy2):
    # This function calculates the distance between two addresses based on the address IDs
    # Try to get the distance from the global 2D list using addy1 and addy2 as indices
    distance = distance_data[addy1][addy2]

    # If the distance is not found (i.e., if the corresponding element in DistanceCSV is an empty string),
    # try to get the distance using addy2 and addy1 as indices
    if distance == '':
        distance = distance_data[addy2][addy1]

    # Return the distance as a float
    return float(distance)


def delivery_simulation(truck, truck_num):
    # Description: This function simulates the delivery process for a truck.

    # Initialize a list to hold the packages that are in transit
    in_transit = []

    # Initialize a list to hold the status logs for the truck
    status_logs = []

    # Add a header to the status_logs
    header = f"Truck\tStatus\t\tTime\t\t\t\tMiles\t\tAddress or Package #"
    status_logs.append(header)

    # Move all packages from the truck to the in_transit list
    for packageID in truck.packages:
        pkg = package_hash.search(packageID)
        in_transit.append(pkg)
    truck.packages.clear()

    # While there are packages in transit, deliver the packages
    while len(in_transit) > 0:
        next_addy = 2000
        next_package = None
        for pkg in in_transit:
            if pkg.pid in [25, 6]:
                next_package = pkg
                next_addy = distance_between(addresses(truck.current_location), addresses(pkg.street_address))
                break
            if distance_between(addresses(truck.current_location), addresses(pkg.street_address)) <= next_addy:
                next_addy = distance_between(addresses(truck.current_location), addresses(pkg.street_address))
                next_package = pkg

        # Calculate the time and log the status when the truck stops at the delivery location
        hours = int(truck.time.total_seconds() // 3600)
        minutes = int((truck.time.total_seconds() % 3600) // 60)
        seconds = int(truck.time.total_seconds() % 60)
        timestamp = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        status_stops = (f"{truck_num}  \tStopped"
                        f" \t{timestamp:<20}"
                        f"{truck.miles:<10.1f}  {next_package.street_address:<30}")
        status_logs.append(status_stops)

        # Deliver the package and update the truck's location, time, and miles
        truck.packages.append(next_package.pid)
        in_transit.remove(next_package)
        truck.miles += next_addy
        truck.current_location = next_package.street_address
        truck.time += datetime.timedelta(hours=next_addy / 18)
        next_package.delivery_time = truck.time
        next_package.departure_time = truck.depart_time

        # Log the status when the package is delivered
        status_delivered = (f"{truck_num}"
                            f"\tDelivered"
                            f"\t{timestamp:<20}"
                            f"\t\t\tPackage {next_package.pid:<10}")
        status_logs.append(status_delivered)

    # Calculate the return distance and time, and update the truck's miles and time
    return_distance = distance_between(addresses(truck.current_location), addresses("4001 South 700 East"))
    truck.miles += return_distance
    truck.time += datetime.timedelta(hours=return_distance / 18)

    # Calculate the time and log the status when the truck arrives back at the hub
    hours = int(truck.time.total_seconds() // 3600)
    minutes = int((truck.time.total_seconds() % 3600) // 60)
    seconds = int(truck.time.total_seconds() % 60)
    time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    status_hub = (f"{truck_num}  \tReturn"
                  f"  \t{time_str:<20}"
                  f"{truck.miles:<10.1f}  4001 South 700 East (hub)\n\n\n")
    status_logs.append(status_hub)

    # Return the status logs for the truck
    return status_logs


def format_datetime(dt):
    # method takes a datetime object or a timedelta object and returns a formatted string representation of it.
    if dt is None:
        return "N/A"
    elif isinstance(dt, datetime.datetime):
        # Format the datetime object as a string in the format 'YYYY-MM-DD HH:MM:SS'
        return dt.strftime('%Y-%m-%d %H:%M:%S')
    elif isinstance(dt, datetime.timedelta):
        # Convert the timedelta object to a string in the format 'HH:MM:SS'
        return str(dt)
    else:
        return "Invalid type"


def print_headers_once(column_widths, parameters, printed_headers):
    """
    This function prints the headers for the package details table, but only once.
    It checks if the headers have been printed before, and if not, it prints them and marks them as printed.

    Time Complexity: O(n) - Constant time complexity.

    Parameters:
    column_widths : A dictionary mapping each parameter to its column width.
    parameters : A list of parameters for which headers are to be printed.
    printed_headers : A list used to track if headers have been printed. If the list is empty, headers are printed.
    """
    # Check if headers have been printed before
    if not printed_headers:
        # Define the headers with appropriate formatting
        headers = {
            'ID': f'\n\n\n\n ID',
            'Address': '\t\tAddress',
            'City': '\tCity',
            'State': '\tState',
            'Zip Code': '\tZip Code',
            'Deadline': '\tDeadline',
            'Weight': '\tWeight',
            'Status': '\t\tStatus',
            'Truck ID': '\tTruck',
            'Departure Time': '\tDeparted',
            'Delivery Time': '\tDelivered'
        }
        # Create a row of headers with appropriate spacing
        header_row = "".join(headers[param].ljust(column_widths[param]) for param in parameters)
        # Print the row of headers
        print(header_row)
        # Print a line of dashes under the headers
        print("—" * sum(column_widths.values()))
        # Mark headers as printed
        printed_headers.append(True)


def print_package_details(package, detail='all', printed_headers=None, detail_titles=None):
    # This function prints the details of a package.
    # Check if printed_headers is None, if so, initialize it as an empty list
    if printed_headers is None:
        printed_headers = []
    # Check if detail_titles is None, if so, initialize it with default values
    if detail_titles is None:
        detail_titles = {
            'a': 'Address',
            'b': 'City',
            'c': 'Zip Code',
            'd': 'State',
            'e': 'Deadline',
            'f': 'Weight',
            'g': 'Status',
            'h': 'Departure Time',
            'i': 'Delivery Time',
            'j': 'Truck ID',
            'k': 'All'
        }

    # Define package details with conditional styling for the 'Status'
    # If the status is "Delivered", it will be displayed in green, if it's "En route", it will be displayed in yellow
    status_labels = {
        "At the hub": f"\tCentral Hub",
        "Delivered": f"\t{package.status}",
        "En route": f"\t{package.status}",
    }
    status = status_labels.get(package.status, package.status)

    # Define the details dictionary with the package attributes
    # The values are formatted with appropriate padding and color for better readability
    # If the status is "En route", color the delivery time detail yellow
    delivery_time_labels = {
        "At the hub": f"\t\t\t{str(package.deliveryTime) if package.deliveryTime else 'N/A'}",
        "Delivered": f"\t\t\t{str(package.deliveryTime) if package.deliveryTime else 'N/A'}",
        "En route": f"\t\t\t{str(package.deliveryTime) if package.deliveryTime else 'N/A'}",
    }
    delivery_time = delivery_time_labels.get(package.status,
                                             f"\t\t\t{str(package.deliveryTime) if package.deliveryTime else 'N/A'}")

    # Add a tab if the length of the delivery time string is less than or equal to time length and the status is either "En route" or "At the hub"
    if len(str(package.deliveryTime)) <= len("0:00:00") and (
            package.status == "En route" or package.status == "At the hub" or package.status == "Delivered"):
        delivery_time = f"{delivery_time}\t"

    # Define truck ID details with conditional styling
    # If the truck ID is None, it will be displayed in red, otherwise, it will be displayed in different colors based on its value
    truck_id_styling = {
        1: f"\t\t\t{str(package.truckID)}",
        2: f"\t\t\t{str(package.truckID)}",
        3: f"\t\t\t{str(package.truckID)}",
    }
    truck_id = truck_id_styling.get(package.truckID, f"\t\t\tN/A")

    # Define the details dictionary with the package attributes
    # The values are formatted with appropriate padding and color for better readability
    details = {
        'ID': f" {str(package.ID)}",
        'Address': f"\t\t{package.street_address}",
        'City': f"\t{package.city}",
        'State': f"\t{package.state}",
        'Zip Code': f"\t{package.zip}",
        'Deadline': f"\t{package.deadline}",
        'Weight': f"\t{str(package.weight)}kg",
        'Status': f"\t{status}",
        'Departure Time': f"\t\t{str(package.departureTime) if package.departureTime else 'N/A'}",
        'Delivery Time': delivery_time,
        'Truck ID': truck_id
    }

    # Define the column widths for each parameter
    column_widths = {
        'ID': 10,
        'Address': 50,
        'City': 20,
        'State': 5,
        'Zip Code': 10,
        'Deadline': 10,
        'Weight': 7,
        'Status': 15,
        'Departure Time': 20,
        'Delivery Time': 20,
        'Truck ID': 40
    }

    # Define the column widths for selected details
    selected_details_column_widths = {
        'ID': 10,
        'Address': 35,
        'City': 35,
        'State': 35,
        'Zip Code': 35,
        'Deadline': 35,
        'Weight': 35,
        'Status': 35,
        'Departure Time': 35,
        'Delivery Time': 35,
        'Truck ID': 35
    }

    # Define the parameter list
    parameters = ['ID', 'Address', 'City', 'State', 'Zip Code', 'Deadline', 'Weight', 'Status', 'Departure Time',
                  'Delivery Time', 'Truck ID']

    # If the detail is 'k', print all details
    if detail == 'k':
        print_headers_once(column_widths, parameters, printed_headers)  # Print headers if not yet printed
        value_row = "".join(details[param].ljust(column_widths[param]) for param in parameters)
        print(value_row)
    else:
        # If the detail is not 'k', print only the selected detail
        if not printed_headers:
            header_id = "ID".ljust(selected_details_column_widths['ID'])
            header_detail = detail_titles[detail].ljust(selected_details_column_widths[detail_titles[detail]])
            header = f"\n\n\n{header_id}\t\t\t{header_detail}"
            print(header)
            print(f"—" * (
                    selected_details_column_widths['ID'] + selected_details_column_widths[detail_titles[detail]]))
            printed_headers.append(True)

        # Format the detail value and print it
        detail_value = "{:<{}}".format(details[detail_titles[detail]],
                                       selected_details_column_widths[detail_titles[detail]])
        print(
            f"Package #{str(package.ID).ljust(selected_details_column_widths['ID'])}"
            f"{detail_value}")


def get_user_input(prompt, validation_func, error_message):
    # This function prompts the user for input, validates the input, and returns it.

    while True:
        user_input = input(prompt)
        if validation_func(user_input):
            return user_input
        else:
            print(error_message)


def get_package_status():
    # query the details of a package at a specific tim
    # package details include the package's address, city, zip code, state, deadline, weight,
    # status, departure time, delivery time, and truck ID.

    # Ask the user to input the time in 24-hour format to view the package statuses for.
    # The input is validated using a regular expression to ensure it matches the HH:MM format.
    user_time_str = get_user_input(
        f"\nEnter the time in 24-hour format you wish to "
        f"view the package statuses for, e.g., enter 13:00 for 1:00 PM: \n> ",
        lambda x: re.match(r'^([01]\d|2[0-3]):([0-5]\d)$', x),
        f"Invalid time format. Please try again."
    )
    # Convert the user input time to a datetime.timedelta object
    (h, m) = map(int, user_time_str.split(":"))
    time_change = datetime.timedelta(hours=h, minutes=m)

    # Ask the user to enter the package ID they wish to view, or press Enter to view all packages.
    # The input is validated to ensure it is either empty or a valid package ID (1-40).
    package_id_input = get_user_input(
        f"\n\nPlease enter the package ID you wish to view, "
        f"or press Enter to view all packages: \n> ",
        lambda x: x == '' or (x.isdigit() and 1 <= int(x) <= 40),
        f"Invalid package ID. Please try again."
    )
    # Convert the user input package ID to an integer, or get a list of all 40 package IDs if the user input is empty
    package_ids = [int(package_id_input)] if package_id_input else range(1, 41)

    # Ask the user to select the parameter they want to view.
    # The input is validated to ensure it is a valid option (a-j or k for all).
    detail_input = get_user_input(
        f"\n\nSelect the details you want to view:\n"
        f"a - Address\n"
        f"b - City\n"
        f"c - Zip Code\n"
        f"d - State\n"
        f"e -Deadline\n"
        f"f - Weight\n"
        f"g - Status\n"
        f"h - Departure Time\n"
        f"i - Delivery Time\n"
        f"j - Truck ID\n"
        f"k - All\n> ",
        lambda x: x in ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k'],
        f"Invalid option. Please try again."
    )

    # Initialize an empty list to track if headers have been printed
    printed_headers = []

    # For each package ID, get the package from the hash table, update its status, and print its details
    for pid in package_ids:
        package = package_hash.search(pid)
        if package:
            package.update_status(time_change)
            print_package_details(package, detail=detail_input, printed_headers=printed_headers)


def main():
    # Initialize each truck instance and assign package IDs as part of the delivery load
    # Grouped package 13 14, 15, 16, 19, 20 per requirements
    truck1 = Truck(18, 0.0, "4001 South 700 East", datetime.timedelta(hours=8),
                   [1, 29, 7, 30, 8, 34, 40, 14, 15, 16, 19, 20, 13, 37, 38, 36])

    # Truck 2 departs after 9:05 AM to accommodate delayed packages. It carries packages with specific time constraints and those designated for Truck 2.
    truck2 = Truck(18, 0.0, "4001 South 700 East", datetime.timedelta(hours=9, minutes=5),
                   # Delayed packages: #6, #28, #32, #33 are not available until 9:05 AM.
                   # Truck-specific packages: #3, #18 as required.
                   # Package #9: Included here to be delivered after the address correction at 10:20 AM.
                   # Remaining packages fill the truck for efficiency and to ensure delivery within deadlines.
                   [3, 18, 6, 28, 32, 33, 25, 12, 9, 22, 24, 11, 10, 5, 4, 21])

    # Truck 3 is used for the remaining packages
    truck3 = Truck(18, 0.0, "4001 South 700 East", datetime.timedelta(hours=11),
                   # This truck fills with the remaining packages to ensure all packages are allocated and delivered.
                   [2, 17, 23, 26, 27, 31, 35, 39])

    # Initialize status logs for each truck
    status_logs_truck1 = delivery_simulation(truck1, 1)
    truck2.depart_time = min(truck1.time, truck2.time)
    status_logs_truck2 = delivery_simulation(truck2, 2)
    status_logs_truck3 = delivery_simulation(truck3, 3)

    # Assign truck IDs after initializing trucks
    assign_packages(truck1, 1)
    assign_packages(truck2, 2)
    assign_packages(truck3, 3)

    # Calculate and display total metrics immediately after simulation
    total_time_corrected = sum(
        (truck.time.total_seconds() - truck.depart_time.total_seconds()) for truck in [truck1, truck2, truck3]) / 3600
    total_distance = sum(truck.miles for truck in [truck1, truck2, truck3])
    total_packages_delivered = sum(len(truck.packages) for truck in [truck1, truck2, truck3])

    # Print total metrics of all trucks after the delivery simulation
    print(f"\n\nTruck Fleet Delivery Results:")
    print(f"Total Distance: {total_distance:.1f} miles")
    print(f"Total Time Spent: {total_time_corrected:.2f} hours")
    print(f"Total Packages Delivered: {total_packages_delivered}")

    # Main program loop
    while True:
        # Display the menu to the user and get the user's choice
        user_input = input(
            f"\n\n\nPlease select an option: "
            f"\n\td - Begin Delivery Simulation"
            f"\n\tl - Lookup Package Status"
            f"\n\tq - Quit\n> ")

        # If the user chooses to quit, exit the program
        if user_input.lower() == 'q':
            break

        # If the user chooses to begin the delivery simulation
        elif user_input.lower() == 'd':

            # Print a message indicating the beginning of the delivery simulation
            print(f"\n\n\nBeginning delivery simulation...\n\n\n")

            # Print Delivery Logs (statusStops, statusDelivered, statusHub)
            # for each truck with a delay of 1 second between each log
            time.sleep(1)
            print(log_truck_data(truck1, 1))
            print("\n".join(status_logs_truck1))
            time.sleep(1)  # Add a delay to simulate the delivery process
            print(log_truck_data(truck2, 2))
            print("\n".join(status_logs_truck2))
            time.sleep(1)  # Add a delay to simulate the delivery process
            print(log_truck_data(truck3, 3))
            print("\n".join(status_logs_truck3))

            # Print a message indicating the completion of the delivery for all trucks
            print(f"\nDelivery complete for all trucks!\n")

            # Print total metrics after the delivery simulation
            time.sleep(1)
            print(f"\n\nTotal Stats:\n")
            print(f"Total Distance: {total_distance:.1f} miles")
            print(f"Total Time Spent: {total_time_corrected:.2f} hours")
            print("Total Packages Delivered: ", total_packages_delivered)

        # If the user chooses to look up package status
        elif user_input.lower() == 'l':
            get_package_status()
        else:
            # If the user enters an invalid choice, display an error message
            print(f"Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
