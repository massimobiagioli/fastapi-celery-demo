class DummyAction:
    def execute(self, initiator: str = "system") -> str:
        return f"Dummy action executed successfully by {initiator}."


def get_dummy_action() -> DummyAction:
    return DummyAction()