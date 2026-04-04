from core.cli_helper import clear


class Menu:
    def __init__(self, title, options, zero_option=None):
        self.title = title
        self.options = options
        self.zero_option = zero_option

    def run(self):
        while True:
            print(f"{self.title}")

            if self.zero_option is not None:
                print(f"0. {self.zero_option[0]}")

            for idx, (text, _) in enumerate(self.options, start=1):
                print(f"{idx}. {text}")

            choice = input("Choose an option: ")

            if not choice.isdigit():
                print("Invalid input.")
                continue

            choice_num = int(choice)

            if choice_num == 0 and self.zero_option is not None:
                self.zero_option[1]()
                break

            choice_idx = choice_num - 1
            if 0 <= choice_idx < len(self.options):
                self.options[choice_idx][1]()
                break
            else:
                print("Invalid input.")