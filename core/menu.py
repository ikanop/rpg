class Menu:
    def __init__(self, title, options):
        self.title = title
        self.options = options

    def run(self):
        while True:
            print(f"\n{self.title}")
            for idx, (text, _) in enumerate(self.options, start=1):
                print(f"{idx}. {text}")

            choice = input("Choose an option: ")

            if not choice.isdigit():
                print("Invalid input.")
                continue

            choice = int(choice) - 1

            if 0 <= choice < len(self.options):
                action = self.options[choice][1]
                action()
                break
            else:
                print("Invalid input.")