class Microwave:
    def __init__(self, displayed_value=0) -> None:
        self._displayed_value = displayed_value

    @property
    def displayed_value(self) -> int:
        return self._displayed_value
        
    def process_button(self, button: str):
        button = button.strip("[]")

        # [*A]
        if button.startswith("*"):
            self._displayed_value *= int(button[1:])
            return

        # [/A]
        if button.startswith("/"):
            self._displayed_value //= int(button[1:])
            return

        # [A->B]
        if "->" in button:
            a, b = button.split("->")
            self._displayed_value = int(str(self._displayed_value).replace(a, b))
            return

        # [oct]
        if button == "oct":
            self._displayed_value = int(oct(self._displayed_value)[2:])
            return

        # [bksp]
        if button == "bksp":
            if self._displayed_value >= 10:
                self._displayed_value = int(str(self._displayed_value)[:-1])
            else:
                self._displayed_value = 0
            return

        # [A]
        self._displayed_value = int(str(self._displayed_value) + button)
