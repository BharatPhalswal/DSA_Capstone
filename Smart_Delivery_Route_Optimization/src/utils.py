
def get_valid_location(graph, message):

    while True:
        location = input(message).strip()

        if location in graph.graph:
            return location

        print("Location does not exist. Please try again.")


def get_valid_distance():

    while True:
        try:
            distance = float(input("Enter distance in km: "))

            if distance > 0:
                return distance

            print("Distance must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")


def display_heading(title):

    print("\n" + "=" * 45)
    print(title.center(45))
    print("=" * 45)
