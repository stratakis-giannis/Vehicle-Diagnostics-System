class OBDSimulator:
    def __init__(self):
        self.supported_pids = {
            "010C": "Engine RPM",
            "010D": "Vehicle Speed"
        }

    def is_supported(self, pid):
        return pid in self.supported_pids