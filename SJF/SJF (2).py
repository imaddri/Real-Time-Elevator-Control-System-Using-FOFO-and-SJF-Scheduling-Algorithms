import time
from collections import deque

# -------------------------------
# CONSTANTS
# -------------------------------
FLOORS = 10           # Total number of floors in the building
DOOR_OPEN = True
DOOR_CLOSED = False
UP = 1                # Elevator moving up
DOWN = -1             # Elevator moving down
STOP = 0              # Elevator is stationary

# -------------------------------
# STATE VARIABLES
# -------------------------------
current_floor = 0          # Current elevator floor
floor_requests = deque()   # Queue of floors where passengers are waiting
active_destinations = set() # Destinations inside the elevator
door_state = DOOR_CLOSED   # Door state
direction = STOP           # Current moving direction of the elevator

# -------------------------------
# DOOR CONTROL FUNCTIONS
# -------------------------------
def open_doors():
    """Open the elevator doors and simulate the opening time."""
    global door_state
    print(f"Doors opening at floor {current_floor}...")
    door_state = DOOR_OPEN
    time.sleep(2)

def close_doors():
    """Close the elevator doors and simulate the closing time."""
    global door_state
    print("Doors closing...")
    door_state = DOOR_CLOSED
    time.sleep(2)

# -------------------------------
# ELEVATOR MOVEMENT
# -------------------------------
def move_elevator(target_floor):
    """
    Move the elevator to the target floor.
    Handles intermediate pickups if someone is waiting on a floor along the way.
    """
    global current_floor, direction

    if target_floor == current_floor:
        print(f"Elevator is already at floor {current_floor}.")
        open_doors()
        close_doors()
        return

    print(f"Processing request for floor {target_floor}...")
    direction = UP if target_floor > current_floor else DOWN

    # Move elevator step by step
    while current_floor != target_floor:
        current_floor += direction
        print(f"Elevator moving {'up' if direction == UP else 'down'} to floor {current_floor}...")
        time.sleep(1)
        
        # Intermediate pickup: stop if someone is waiting on the way
        if current_floor in floor_requests:
            print(f"Picking up person at floor {current_floor} on the way to floor {target_floor}.")
            floor_requests.remove(current_floor)
            open_doors()
            destination = request_destination()
            active_destinations.add(destination)
            close_doors()

    print(f"Arrived at floor {target_floor}.")
    direction = STOP
    open_doors()
    close_doors()

# -------------------------------
# PASSENGER DESTINATION INPUT
# -------------------------------
def request_destination():
    """Ask passenger for their desired floor and validate the input."""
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
# PROCESSING REQUESTS
# -------------------------------
def process_requests():
    """
    Process all floor requests and active destinations.
    Elevator handles pickups along the way and delivers passengers to their destinations.
    """
    global floor_requests, active_destinations, current_floor

    while floor_requests or active_destinations:
        # Handle waiting passengers first
        while floor_requests:
            next_request = floor_requests.popleft()
            move_elevator(next_request)
            destination = request_destination()
            active_destinations.add(destination)
        
        # Deliver passengers to their selected destinations
        if active_destinations:
            # Choose the closest destination to current floor
            closest_destination = min(active_destinations, key=lambda x: abs(x - current_floor))
            active_destinations.remove(closest_destination)
            move_elevator(closest_destination)
            print(f"You have arrived at your destination: floor {closest_destination}.")
    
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

        if user_input.strip():
            # Validate and enqueue requested floors
            for token in user_input.split():
                try:
                    requested_floor = int(token)
                    if 0 <= requested_floor < FLOORS:
                        if requested_floor not in floor_requests:
                            floor_requests.append(requested_floor)
                            print(f"Request for floor {requested_floor} has been added.")
                        else:
                            print(f"Floor {requested_floor} is already requested.")
                    else:
                        print(f"Floor {requested_floor} is invalid. Please try again.")
                except ValueError:
                    print(f"Invalid input: {token}. Please enter valid floor numbers.")

            # Process the queued requests
            process_requests()

# -------------------------------
# PROGRAM ENTRY POINT
# -------------------------------
if __name__ == "__main__":
    main()
