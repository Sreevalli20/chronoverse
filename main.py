from simulation.chrono_engine import chrono_jump

def main():
    print("🚀 Welcome to ChronoVerse - The Real-Time AI Time Machine 🚀")
    year = int(input("Enter year to travel: "))
    location = input("Enter location: ")
    
    message, world_state = chrono_jump(year, location)
    print(message)
    print("\nWorld State Summary:")
    for k, v in world_state.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
