queue = [("Selena","Good for you"), ("Drake","God's plan"),("Naits","I don't waana be here")]

def show_queue():
  print("The queue goes here!")

def add_singer():
  print("The singer is added here.")

def remove_singer():
  print("The singer is removed")

def start_app(queue):
  print("=" * 50)
  print()
  print(" " * 6 + "Welcome to sing out: A Karaoke Queue Manager ")
  print()
  print("=" * 50)
  
  Is_running = True

  while Is_running:
    print()
    show_queue()
    print("Options: add / remove / quit")
    command = input(">> ")

    if command == "quit":
      Is_running = False
      print("See yah later!")
    elif command == "add":
      add_singer()
    elif command == "remove":
      remove_singer()
    else:
      print(f"Your typed /{command}/")

start_app(queue)