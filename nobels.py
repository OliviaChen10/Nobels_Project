import json

def search_nobel(year, category):
    """Reads a JSON file, converts it into a dictionary
    Loops through the dictionary to find the nobel winners
    of a certain year/category"""

    # open json file
    with open('nobels.json', 'r') as infile:
        winner_dict = json.load(infile)

    # loop through the dictionary
    # if the index is equal to the inputted year AND category
    # create a new dictionary with the laureates info only
    for index in range(0, len(winner_dict["prizes"])):
        if (winner_dict["prizes"][index]["year"] == year) and (winner_dict["prizes"][index]["category"] == category):
            new_dict = winner_dict["prizes"][index]["laureates"]

            # initialize a list to store surnames
            surnames = []

            # loop through the newly created dictionary of laureates
            # add the surname to the list
            for index2 in range(0, len(new_dict)):
                surnames.append(new_dict[index2]["surname"])

            # sort list alphabetically
            sorted_surnames = sorted(surnames)

            return sorted_surnames


# result = search_nobel("2023", "physics")
# print(result)