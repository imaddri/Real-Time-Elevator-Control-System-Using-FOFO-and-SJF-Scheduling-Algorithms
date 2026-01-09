import time
from collections import deque

# -------------------------------
# CONSTANTS
# -------------------------------
FLOORS = 5
DOOR_OPEN = True
DOOR_CLOSED = False
UP = 1
DOWN = -1
STOP = 0

# -------------------------------
# STATE VARIABLES
# -------------------------------
current_floor = 0
floor_requests = deque()       # People waiting on floors
destination_queue = deque()    # Destinations selected inside elevator
picked_up = set()              # Keeps track of floors where pickup occurred
door_state = DOOR_CLOSED
direction = STOP

# -------------------------------
# DOOR CONTROL FUNCTIONS
# -------------------------------
def open_doors():
    """Open the elevator doors."""
    global door_state
    print(f"Doors opening at floor {current_floor}...")
    door_state = DOOR_OPEN
    time.sleep(2)

def close_doors():
    """Close the elevator doors."""
    global door_state
    print("Doors closing...")
    door_state = DOOR_CLOSED
    time.sleep(2)

# -------------------------------
# ELEVATOR MOVEMENT
# -------------------------------
def move_elevator(target_floor):
    """Move the elevator to the target floor."""
    global current_floor, direction

    if target_floor == current_floor:
        print(f"Elevator is already at floor {current_floor}.")
        open_doors()
        close_doors()
        return

    print(f"Processing request for floor {target_floor}...")

    direction = UP if target_floor > current_floor else DOWN

    while current_floor != target_floor:
        current_floor += direction
        print(f"Elevator moving {'up' if direction == UP else 'down'} to floor {current_floor}...")
        time.sleep(1)

    print(f"Arrived at floor {target_floor}.")
    direction = STOP
    open_doors()
    close_doors()

# -------------------------------
# DESTINATION SELECTION
# -------------------------------
def request_destination():
    """Prompt the passenger to select a destination floor."""
    while True:
        try:
            destination = int(input(f"You are at floor {current_floor}. Enter your destination floor (0-{FLOORS - 1}): "))
            if 0 <= destination < FLOORS:
                print(f"Destination floor {destination} has been added.")
                return destination
            else:
                print("Invalid floor. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a valid floor number.")

# -------------------------------
# REQUEST PROCESSING
# -------------------------------
def process_requests():
    """Process all floor requests and destinations."""
    global floor_requests, destination_queue, picked_up, current_floor

    while floor_requests or destination_queue:

        # Handle new pickups from waiting floors
        if floor_requests:
            next_request = floor_requests.popleft()
            move_elevator(next_request)
            picked_up.add(next_request)

            # Ask passenger for destination
            person_destination = request_destination()
            destination_queue.append(person_destination)

            # Handle intermediate pickups along the way
            while current_floor != person_destination:
                step = UP if person_destination > current_floor else DOWN
                next_floor = current_floor + step

                if next_floor in floor_requests:
                    print(f"Picking up person at floor {next_floor} on the way to floor {person_destination}.")
                    floor_requests.remove(next_floor)
                    move_elevator(next_floor)
                    picked_up.add(next_floor)

                    # Ask newly picked up passenger for destination
                    picked_up_destination = request_destination()
                    destination_queue.append(picked_up_destination)
                else:
                    current_floor = next_floor
                    print(f"Elevator passing floor {current_floor} on the way to floor {person_destination}...")
                    time.sleep(1)

            # Final drop-off
            move_elevator(person_destination)
            print(f"Person from floor {next_request} has been delivered to floor {person_destination}.")

        # Handle pending destinations inside the elevator
        if destination_queue:
            next_destination = destination_queue.popleft()
            move_elevator(next_destination)
            print(f"You have arrived at your destination: floor {next_destination}.")

    print(f"All requests completed. Elevator is now at floor {current_floor}.")

# -------------------------------
# MAIN CONTROL LOOP
# -------------------------------
def main():
    global floor_requests

    print("Elevator Control System")
    print("------------------------")

    while True:
        print(f"\nElevator is currently at floor {current_floor}.")
        user_input = input(f"Enter the floor numbers to request (0-{FLOORS - 1}, separated by spaces) or -1 to exit: ")

        if "-1" in user_input:
            print(f"Shutting down the system. Elevator stopped at floor {current_floor}. Thank you for using the elevator!")
            break

        # Add valid floor requests
        if user_input.strip():
            for token in user_input.split():
                try:
                    requested_floor = int(token)
                    if 0 <= requested_floor < FLOORS:
                        floor_requests.append(requested_floor)
                        print(f"Request for floor {requested_floor} has been added.")
                    else:
                        print(f"Floor {requested_floor} is invalid. Please try again.")
                except ValueError:
                    print(f"Invalid input: {token}. Please enter valid floor numbers.")

            process_requests()

# -------------------------------
# PROGRAM ENTRY POINT
# -------------------------------
if __name__ == "__main__":
    main()
