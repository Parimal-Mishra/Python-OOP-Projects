from dataclasses import dataclass


@dataclass
class Patient:
    """Simple patient record.

    Attributes:
        name: Patient full name.
        status: Triage status (0=normal, 1=urgent, 2=super-urgent).
    """
    name: str
    status: int
